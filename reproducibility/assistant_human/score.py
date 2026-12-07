"""Score the frozen responses and write one DNE report per matched item."""
import argparse
import csv
import hashlib
import math
import urllib.request
from collections import Counter
from pathlib import Path
from statistics import mean

import numpy as np
import pyarrow.parquet as pq

from items import digest, load_sources, prompt_text

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
CLASSES = "airplane automobile bird cat deer dog frog horse ship truck".split()
LINKS = {
    "vision": ("CIFAR-10H", "https://doi.org/10.1109/ICCV.2019.00971"),
    "cloze": ("English sentence norms", "https://doi.org/10.3758/s13428-020-01351-1"),
    "logic": ("CCOBRA syllogistic data", "https://doi.org/10.1111/tops.12487"),
    "choice": ("choices13k", "https://github.com/jcpeterson/choices13k"),
    "imagery": ("Glasgow Norms", "https://doi.org/10.3758/s13428-018-1099-3"),
}
FIELDS = """phase family source_key answer reference n left right right_encoded
human_answer_share human_pair_agreement vision_stratum expected_value_a expected_value_b
human_sd midpoint_error left_minus_right""".split()


def table(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check_sources(root, fetch):
    for row in table(HERE / "sources.tsv"):
        path = root / row["file"]
        if fetch and not path.exists():
            with urllib.request.urlopen(row["url"], timeout=120) as response:
                data = response.read()
            if hashlib.sha256(data).hexdigest() != row["sha256"]:
                raise ValueError(f"Downloaded bytes differ from study snapshot: {path.name}")
            root.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"Source checksum failed for {path.name}")


def phrase(code):
    if code == "NVC":
        return "no offered conclusion follows"
    q, s, p = code
    return {"A": f"all {s} are {p}", "E": f"no {s} are {p}", "I": f"some {s} are {p}",
            "O": f"some {s} are not {p}"}[q]


def holds(code, world):
    q, s, p = code
    left, right = world[s], world[p]
    return {"A": left <= right, "E": left.isdisjoint(right),
            "I": bool(left & right), "O": bool(left - right)}[q]


def entailed(premises):
    # For unary categorical predicates, only the occupancy of each Venn region matters.
    options = [q + endpoints for q in "AIEO" for endpoints in ("AC", "CA")]
    valid = set(options)
    models = 0
    for occupancy in range(1, 128):
        regions = [i for i in range(1, 8) if occupancy & (1 << (i-1))]
        world = {label: {i for i in regions if i & (1 << bit)}
                 for bit, label in enumerate("ABC")}
        if all(world.values()) and all(holds(code, world) for code in premises):
            valid.intersection_update(code for code in options if holds(code, world))
            models += 1
    assert models > 0
    return sorted(valid) or ["NVC"]


def pair_agreement(counts):
    n = sum(counts)
    return sum(c * (c-1) for c in counts) / (n * (n-1))


def score_item(r, key, sources, labels, strata):
    counts, contexts, logic, risks, lotteries, words = sources
    family, answer = r["family"], r["answer"]
    key_text = hashlib.sha256(key.encode()).hexdigest() if family == "cloze" else str(key)
    assert r["source_key"] == key_text
    if family == "vision":
        distribution = dict(zip(CLASSES, map(int, counts[key])))
        reference = CLASSES[int(labels[key])]
        n = sum(distribution.values())
        assert answer in CLASSES
        r.update(reference=reference, n=n, left=int(answer == reference), right=distribution[reference]/n,
                 human_answer_share=distribution[answer]/n, human_pair_agreement=pair_agreement(distribution.values()),
                 vision_stratum=strata[key])
        title = f"How was CIFAR image {key} classified?"
        body = (f"The dataset label is **{reference}**. The assistant chose **{answer}**. "
                f"Of {n} human judgments, {distribution[reference]} chose the reference and {distribution[answer]} chose the assistant’s answer. "
                f"Two distinct judgments drawn from this image agree with probability {r['human_pair_agreement']:.1%}. "
                f"The image came from the {strata[key]} consensus stratum.")
    elif family == "cloze":
        row = contexts[key]
        k = int(row[1])
        assert len(row) == 4 + 2*k
        rates = dict(zip((v.lower() for v in row[4:4+k]), map(float, row[4+k:])))
        reference = row[4].lower()
        assert rates[reference] == float(row[3]) == max(rates.values())
        r.update(reference=reference, left=int(answer.lower() == reference), right=rates[reference],
                 human_answer_share=rates.get(answer.lower(), 0.0))
        title = f"Did the assistant supply the first-ranked completion “{reference}”?"
        tied = sum(v == rates[reference] for v in rates.values())
        body = (f"The assistant completed this sentence with **{answer}**. The first-ranked human completion was **{reference}** "
                f"({rates[reference]:.0%}). The norms list {k} distinct completions. The published share for the assistant’s word "
                f"was {r['human_answer_share']:.0%} at the file’s precision. {tied} completion(s) reached the displayed maximum. "
                f"The primary comparison uses the first-listed word. The reproduction script identifies the full prompt by its SHA-256 key.")
    elif family == "logic":
        premises = key.split("/")
        valid = entailed(premises)
        votes = Counter(logic[key])
        n = sum(votes.values())
        assert answer in {q+end for q in "AIEO" for end in ("AC","CA")} | {"NVC"}
        good = sum(votes[q] for q in valid)
        r.update(reference=" ".join(valid), n=n, left=int(answer in valid), right=good/n,
                 human_answer_share=votes[answer]/n, human_pair_agreement=pair_agreement(votes.values()))
        title = f"What follows from {phrase(premises[0])} and {phrase(premises[1])}?"
        permitted = ", ".join(phrase(c) for c in valid)
        body = (f"The assistant answered **{phrase(answer)}**. Enumerating the possible membership patterns with nonempty "
                f"categories permits the following response(s): **{permitted}**. Of {n} participants, {good} selected an "
                f"accepted response and {votes[answer]} selected the same option as the assistant. Two distinct participants’ "
                f"responses agree exactly with probability {r['human_pair_agreement']:.1%}. The study used ordinary category words, "
                f"while the assistant received abstract letters.")
    elif family == "choice":
        row, lotteries_here = risks[key], lotteries[str(key)]
        n, rate = int(row["n"]), float(row["bRate"])
        assert answer in {"A","B"} and 0 <= rate <= 1
        def expected(option):
            outcomes = lotteries_here[option]
            assert math.isclose(sum(p for p,v in outcomes), 1, abs_tol=1e-6)
            return sum(p*v for p,v in outcomes)
        a, b = expected("A"), expected("B")
        r.update(reference="rate of B", n=n, left=int(answer == "B"), right=rate,
                 human_answer_share=rate if answer == "B" else 1-rate, expected_value_a=a, expected_value_b=b)
        title = f"Which lottery did people choose on problem {row['Problem']}?"
        body = (f"**{prompt_text(family,key,sources)}.** The assistant chose **{answer}**. Across {n} people making "
                f"five choices each without feedback, the mean B choice rate was {rate:.1%}. The mean rate for the "
                f"assistant’s choice was {r['human_answer_share']:.1%}. Expected payoffs were {a:.3g} for A and {b:.3g} for B. "
                f"Either choice is admissible.")
    else:
        row = words[key]
        n, value, sd = int(float(row["imagine_n"])), float(row["imagine_mean"]), float(row["imagine_sd"])
        assert 1 <= int(answer) <= 7 and 1 <= value <= 7 and n>0
        r.update(reference="mean imageability", n=n, left=int(answer), right=value, human_sd=sd, midpoint_error=abs(4-value))
        title = f"How easy did people find “{key}” to imagine?"
        body = (f"The assistant estimated a typical human rating of **{answer}/7** for **{key}**. The mean of {n} "
                f"human ratings was **{value:.2f}/7**, with a standard deviation of {sd:.2f}. The estimate was "
                f"{abs(int(answer)-value):.2f} points from the mean. Always answering the midpoint of 4 would be "
                f"{abs(4-value):.2f} points from it.")
    r["right_encoded"] = 2**r["right"]
    r["left_minus_right"] = r["left"]-r["right"]
    assert math.isclose(math.log2(r["right_encoded"]), r["right"], abs_tol=1e-12)
    return title, body


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("--fetch", action="store_true", help="download missing input files before verification")
    parser.add_argument("--output", type=Path, default=PROJECT, help="destination root for results and phase notes")
    args = parser.parse_args()
    check_sources(args.source_dir, args.fetch)
    keys, sources = load_sources(args.source_dir)
    labels = pq.read_table(args.source_dir / "cifar_test.parquet", columns=["label"])["label"].to_numpy()
    votes = sources[0]
    assert votes.shape == (10000,10) and len(labels) == len(votes) and (votes.sum(axis=1)>0).all()
    ordering = sorted(range(len(votes)), key=lambda i:(max(votes[i])/sum(votes[i]), digest("tie",i)))
    strata = {k: "lower" if i < 1000 else "middle" if i < 5000 else "upper" for i,k in enumerate(ordering)}
    frozen = table(PROJECT / "results/assistant_human/assistant_responses.tsv")
    items = [(f,k) for f, group in keys.items() for k in group]
    assert len(frozen) == len(items) == 300
    results = args.output / "results/assistant_human"
    notes = args.output / "notes/assistant_human"
    results.mkdir(exist_ok=True, parents=True)
    notes.mkdir(exist_ok=True, parents=True)
    for phase,(r,(family,key)) in enumerate(zip(frozen,items),353):
        assert int(r["phase"]) == phase and r["family"] == family
        title, body = score_item(r,key,sources,labels,strata)
        units = "1–7 rating points" if family == "imagery" else "a B-choice indicator and a B-choice rate" if family == "choice" else "a target-match indicator and a human target-match rate"
        study,url = LINKS[family]
        report = (f"# Phase {phase} — {title}\n\n{body}\n\n"
                  f"The direct DNE pair is **[{r['left']} ∣ {r['right']:.5f}]**, using {units}. "
                  f"Its base-two encoding is **[{r['left']} ∣ {r['right_encoded']:.5f}]**. Taking the logarithm of the second coordinate recovers the human value.\n\n"
                  f"Source key: `{r['source_key']}`. [{study}]({url}) · [Study design and results](../ASSISTANT_HUMAN_353_652.md) · [Frozen responses](../../results/assistant_human/assistant_responses.tsv)\n")
        (notes / f"PHASE_{phase}.md").write_text(report, encoding="utf-8")
    with (results / "comparisons.tsv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(frozen)
    with (results / "family_means.tsv").open("w", newline="") as f:
        writer = csv.writer(f,delimiter="\t",lineterminator="\n")
        writer.writerow(["family","items","mean_left","mean_right","geometric_mean_encoded_right","mean_absolute_gap"])
        for family in keys:
            group = [r for r in frozen if r["family"] == family]
            h = mean(r["right"] for r in group)
            encoded = math.exp(mean(math.log(r["right_encoded"]) for r in group))
            assert math.isclose(math.log2(encoded), h, abs_tol=1e-12)
            writer.writerow([family,len(group),mean(r["left"] for r in group),h,encoded,mean(abs(r["left_minus_right"]) for r in group)])


if __name__ == "__main__":
    main()

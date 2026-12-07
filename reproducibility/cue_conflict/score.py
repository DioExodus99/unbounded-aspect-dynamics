"""Match the three frozen passes to published responses on the same pictures."""
import argparse
from collections import Counter, defaultdict
import csv
from itertools import groupby
from math import exp, isclose, log, log2
from pathlib import Path
from statistics import mean

from displays import CATEGORIES, SOURCE, TASKS, select, write_table

ROOT = Path(__file__).resolve().parents[2]
FROZEN = ROOT / "results/cue_conflict"
SUFFIX = {"neutral": "", "shape": "-content-guessing", "texture": "-texture-guessing"}
NETWORKS = ("alexnet", "googlenet", "vgg")


def read_tsv(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def read_frozen(records):
    out = {}
    for wave, filename in enumerate(("neutral_responses", "second_pass", "third_pass"), 1):
        rows = read_tsv(FROZEN / (filename + ".tsv"))
        expected = {(r["phase"], r["task"]) for r in records if r["wave"] == wave}
        assert len(rows) == len(expected) == 100
        assert {(int(r["phase"]), r["task"]) for r in rows} == expected
        for r in rows:
            assert r["response"] in CATEGORIES
            out[int(r["phase"])] = r["response"]
    return out


def source_responses(source, task, sample, observer):
    name = "style-transfer-512-nomask" + SUFFIX[task] + "-experiment"
    p = source / "raw-data" / name / f"{name}_{observer}_session_1.csv"
    responses = {}
    with p.open() as f:
        for r in csv.DictReader(f):
            image = r["imagename"].split("_")[-1]
            if image not in sample:
                continue
            assert image not in responses and r["category"] == sample[image]["shape"]
            assert r["subj"] == observer and r["object_response"] in CATEGORIES + ["na"]
            responses[image] = r["object_response"]
    assert responses.keys() == sample.keys()
    return responses


def cue(label, item):
    if label == item["shape"]:
        return "shape"
    if label == item["texture"]:
        return "texture"
    return "timeout" if label == "na" else "other"


def per_phase(r, label, humans):
    name = r["file"]
    votes = Counter(person[name] for person in humans.values())
    classified = Counter()
    for value, count in votes.items():
        classified[cue(value, r)] += count
    target = "texture" if r["task"] == "texture" else "shape"
    n = sum(votes.values())
    valid = n - votes["na"]
    right = classified[target] / n
    return dict(**r, target=target, assistant=label, assistant_cue=cue(label, r),
                human_n=n, human_shape=classified["shape"], human_texture=classified["texture"],
                human_other=classified["other"], timeout=votes["na"],
                human_exact=votes[label], left=int(label == r[target]), right=right,
                encoded_right=2**right, right_valid=classified[target]/valid if valid else "",
                votes=" ".join(f"{c}={votes[c]}" for c in sorted(votes)))


def summarize(task, rows, people):
    groups = defaultdict(list)
    for r in rows:
        groups[r["shape"]].append(r)
    null = []
    for r in rows:
        peers = [q["file"] for q in groups[r["shape"]] if q["file"] != r["file"]]
        null.append(mean(h[q] == r["assistant"] for h in people.values() for q in peers))
    hshape = sum(r["human_shape"] for r in rows)
    htexture = sum(r["human_texture"] for r in rows)
    n = sum(r["human_n"] for r in rows)
    ashape = sum(r["assistant_cue"] == "shape" for r in rows)
    atexture = sum(r["assistant_cue"] == "texture" for r in rows)
    encoded = exp(mean(log(r["encoded_right"]) for r in rows))
    right = mean(r["right"] for r in rows)
    assert isclose(log2(encoded), right, abs_tol=1e-12)
    assert all(isclose(log2(r["encoded_right"]), r["right"], abs_tol=1e-12) for r in rows)
    return dict(task=task, items=len(rows), human_trials=n, assistant_shape=ashape,
                assistant_texture=atexture, assistant_other=len(rows)-ashape-atexture,
                human_shape=hshape, human_texture=htexture,human_other=sum(r["human_other"] for r in rows),
                timeout=sum(r["timeout"] for r in rows), assistant_shape_given_either=ashape/(ashape+atexture),
                human_shape_given_either=hshape/(hshape+htexture), target_left=mean(r["left"] for r in rows),
                target_right=right, encoded_right_mean=encoded, human_target_among_responses=
                sum(r["human_n"]*r["right"] for r in rows)/(n-sum(r["timeout"] for r in rows)),
                human_target_valid_equal_image=mean(r["right_valid"] for r in rows if r["right_valid"] != ""),
                exact_agreement=mean(r["human_exact"]/r["human_n"] for r in rows),
                other_image_same_shape_agreement=mean(null))


def page(r):
    phase, task = r["phase"], r["task"]
    title = {"neutral": "Which category was chosen first?", "shape": "Which shape could be named?",
             "texture": "Which surface pattern could be named?"}[task]
    return f"""# Phase {phase} — {title}

The picture combines the outline of a **{r['shape']}** with surface features from a **{r['texture']}**. The assistant chose **{r['assistant']}**. The designated score for this pass counts matches to **{r['target']}**. In the neutral condition either cue can motivate a reasonable answer.

| Human response on this picture | Count |
| --- | ---: |
| Shape category | {r['human_shape']} |
| Texture category | {r['human_texture']} |
| Another category | {r['human_other']} |
| Timeout | {r['timeout']} |

{r['human_exact']} of {r['human_n']} human trials matched the assistant’s exact category. The direct DNE pair is [{r['left']} ∣ {r['right']:.2f}]. Encoding the human fraction in probability units gives a positive right coordinate of {r['encoded_right']:.6f}. This phase measures reported categories.

[Original image](https://github.com/rgeirhos/texture-vs-shape/blob/{SOURCE}/stimuli/style-transfer-preprocessed-512/{r['shape']}/{r['file']}) · [Protocol](../../reproducibility/cue_conflict/PROTOCOL.md) · [All comparisons and denominators](../../results/cue_conflict/comparisons.tsv) · [Series findings](../CUE_CONFLICT_953_1252.md)
"""


def score(source, output):
    records = select(source)
    frozen = read_frozen(records)
    sample = {r["file"]: r for r in records}
    out = output / "results/cue_conflict"
    notes = output / "notes/cue_conflict"
    out.mkdir(parents=True, exist_ok=True)
    notes.mkdir(parents=True, exist_ok=True)
    rows, summaries, subject_results, networks = [], [], [], []
    for task, block in groupby(records, key=lambda r: r["task"]):
        block = list(block)
        label_key = "texture" if task == "texture" else "shape"
        people = {}
        for i in range(1, 11):
            subject = f"subject-{i:02}"
            person = source_responses(source, task, sample, subject)
            people[subject] = person
            subject_results.append(dict(task=task, observer=subject, trials=len(person),
                target_matches=sum(person[name] == r[label_key] for name, r in sample.items()),
                no_response=sum(v == "na" for v in person.values())))
        scored = [per_phase(r, frozen[r["phase"]], people) for r in block]
        rows.extend(scored)
        summaries.append(summarize(task, scored, people))
        if task == "neutral":
            for network in NETWORKS:
                decisions = source_responses(source, task, sample, network)
                counts = Counter(cue(v, sample[f]) for f,v in decisions.items())
                networks.append(dict(network=network, images=len(decisions), shape=counts["shape"],
                    texture=counts["texture"], other=counts["other"], timeout=counts["timeout"]))
    assert len(rows) == 300 and len(sample) == 100
    write_table(out/"comparisons.tsv", rows)
    write_table(out/"task_summary.tsv", summaries)
    write_table(out/"observers.tsv", subject_results)
    write_table(out/"published_network_baselines.tsv", networks)
    by_file = defaultdict(dict)
    for r in rows:
        by_file[r["file"]][r["task"]] = r
        (notes / f"PHASE_{r['phase']}.md").write_text(page(r))
    paired = []
    for name, passes in sorted(by_file.items()):
        n, s, t = (passes[k] for k in TASKS)
        paired.append(dict(file=name, neutral_phase=n["phase"], shape_phase=s["phase"], texture_phase=t["phase"],
                           shape=s["shape"], texture=t["texture"], directed_first="shape" if s["wave"]==2 else "texture",
                           neutral_label=n["assistant"], shape_label=s["assistant"], texture_label=t["assistant"],
                           both_correct=int(s["left"] and t["left"]), changed_label=int(s["assistant"]!=t["assistant"]),
                           recovered_new_cue=int((s["left"] and n["assistant"]!=s["shape"]) or
                                                 (t["left"] and n["assistant"]!=t["texture"])),
                           human_neutral_shape=n["human_shape"]/n["human_n"], human_neutral_texture=n["human_texture"]/n["human_n"],
                           human_directed_shape=s["right"], human_directed_texture=t["right"]))
    write_table(out/"within_image.tsv", paired)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    score(args.source, args.output)

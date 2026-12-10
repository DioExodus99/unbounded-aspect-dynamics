"""Compute exact finite-distribution scores; there is no Monte Carlo sampling."""
import argparse
import csv
import gzip
import io
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "taste_repeats"))
from analyze import sphere

DATA = HERE.parents[1] / "results/assistant_comparison/report_replay"
FIRST = 65205
BASES = (.1, .3, .5, .7, .9)
FLIPS = (0, .25, .5, .75, 1)
RELIABILITIES = (.5, .65, .8, .9, 1)
VIEWS = {"answer": (3,), "current": (1, 3), "answers": (2, 3), "full": (0, 1, 2, 3)}
RIVALS = ("frozen", "indexed")
PRIORS = (.5, .2, .4, .6, .8)
QUESTIONS = (
    "Can an observer identify the source better than the prior allows",
    "How much does observing the record improve squared probability error",
    "What uncertainty about the source disappears after observing the record",
    "Which fraction of records can arise from just one source",
    "Would a second independent episode improve identification accuracy",
)


def distribution(p, q, s, view, rival):
    cols = VIEWS[view]
    probs = np.zeros((2, 2**len(cols)))
    matched = np.zeros(probs.shape[1])
    for x, y, a, b in product((0, 1), repeat=4):
        stimulus = (p if x else 1-p) * (q if x != y else 1-q)
        old = s if a == x else 1-s
        new = s if b == y else 1-s
        key = 0
        for col in cols:
            key = 2*key + (x, y, a, b)[col]
        reuse = rival == "frozen" or x == y
        probs[0, key] += stimulus * old * new
        probs[1, key] += stimulus * old * (float(a == b) if reuse else new)
        matched[key] += stimulus * old * new
    assert np.allclose(probs.sum(axis=1), 1) and np.array_equal(probs[0], matched)
    return probs


def entropy(p):
    p = np.asarray(p)
    term = lambda x: x * np.log2(np.where(x > 0, x, 1.))
    return -(term(p) + term(1-p))


def components(laws, prior):
    f, g = laws
    a, b = prior*f, (1-prior)*g
    mass = a+b
    post = np.divide(a, mass, out=np.zeros_like(a), where=mass > 0)
    one = np.maximum(a, b).sum()
    two = np.maximum(prior*np.outer(f, f), (1-prior)*np.outer(g, g)).sum()
    return [(one, max(prior, 1-prior)),
            (prior*(1-prior), np.dot(mass, post*(1-post))),
            (entropy(prior), np.dot(mass, entropy(post))),
            (a[g == 0].sum(), b[f == 0].sum()), (two, one)]


def result(node, ab):
    a, b = ab
    return a+b if node == 3 else a-b


def fmt(value):
    return format(float(value) if abs(value) > 1e-14 else 0., ".12g")


def records():
    phase = FIRST
    for p, q, s, view, rival in product(BASES, FLIPS, RELIABILITIES, VIEWS, RIVALS):
        laws = distribution(p, q, s, view, rival)
        scores = [components(laws, prior) for prior in PRIORS]
        matched_scores = components([laws[0], laws[0]], .5)
        start = phase
        for node, stem in enumerate(QUESTIONS):
            ab = scores[0][node]
            x, y, z = sphere(*ab)
            assert abs(x*x + y*y + z*z - 1) < 1e-12
            assert max(abs(x/(1-z)-ab[0]), abs(y/(1-z)-ab[1])) < 1e-12
            assert abs(result(node, matched_scores[node])) < 1e-12
            question = (f"{stem} with {view} access against {rival} replay, given old-right "
                        f"rate {p:g}, switch rate {q:g} and reading accuracy {s:g}?")
            row = dict(phase=phase, parent=start if node else "design", p=p, q=q, s=s,
                       view=view, rival=rival, node=node+1, question=question,
                       first=fmt(ab[0]), second=fmt(ab[1]), score=fmt(result(node, ab)))
            for prior, matrix in zip(PRIORS[1:], scores[1:]):
                row[f"prior_{int(100*prior)}"] = fmt(result(node, matrix[node]))
            row.update(chart_x=fmt(x), chart_y=fmt(y), chart_z=fmt(z))
            yield row
            phase += 1


def write():
    DATA.mkdir(parents=True, exist_ok=True)
    rows = list(records())
    assert len(rows) == len({r["question"] for r in rows}) == 5000
    for i in range(0, len(rows), 250):
        batch = rows[i:i+250]
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=batch[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(batch)
        file = DATA / f'phases_{batch[0]["phase"]}_{batch[-1]["phase"]}.tsv.gz'
        file.write_bytes(gzip.compress(buffer.getvalue().encode(), mtime=0))
    primary = [r for r in rows if (r["p"],r["q"],r["s"],r["view"]) == (.5,.5,.9,"full")]
    sensitivity = {f"{v}/{k}":sum(abs(float(r["score"])) > 1e-11 for r in rows
                                   if r["view"]==v and r["rival"]==k and r["node"]==1)
                   for v in VIEWS for k in RIVALS}
    summary = {"phases":len(rows), "settings":len(rows)//5, "prior_checks":len(rows)*4,
               "primary_phases":primary, "identifiable_settings_out_of_125":sensitivity}
    (DATA / "grid_summary.json").write_text(json.dumps(summary, indent=2) + "\n")


def show(phase):
    if not FIRST <= phase < FIRST+5000:
        raise SystemExit("Phase must be in 65205–70204.")
    start = FIRST + (phase-FIRST)//250*250
    with gzip.open(DATA / f"phases_{start}_{start+249}.tsv.gz", "rt") as f:
        row = next(r for r in csv.DictReader(f, delimiter="\t") if int(r["phase"]) == phase)
    for key, val in row.items():
        print(f"{key}: {val}")
    print("Who supplies the reports? One two-reading fresh reporter or its named rival.")
    print("What is reported? Binary left/right answers to the two inputs.")
    print("Where can the observer look?", row["view"], VIEWS[row["view"]], "(positions in old input, new input, old answer, new answer).")
    print("Why might this record identify the source? Only unequal probabilities carry evidence.")
    print("When are records collected? One episode for nodes 1–4, two independent episodes for node 5.")
    print("How is the rival produced?", "Repeat the old answer." if row["rival"]=="frozen" else "Reuse a sampled answer whenever the input recurs in the episode.")
    print("If the display changes, how often does it happen here?", row["q"])
    print("Can this measure the presence of experience? Experience is unobserved under both candidate laws.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", type=int)
    args = parser.parse_args()
    show(args.phase) if args.phase is not None else write()

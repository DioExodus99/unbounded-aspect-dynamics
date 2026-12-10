"""Independently enumerate hidden events as integer counts and verify every released score."""
import csv
import gzip
import json
import math
from collections import Counter
from itertools import product
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "results/assistant_comparison/report_replay"
VIEWS = {"answer": (3,), "current": (1, 3), "answers": (2, 3), "full": (0, 1, 2, 3)}
PRIORS = (.5, .2, .4, .6, .8)
DENOM = 100**4


def counts(p, q, s, view, rival):
    dist = [Counter(), Counter(), Counter()]
    for x, switch, err1, err2 in product(range(2), repeat=4):
        weight = math.prod(k if b else 100-k for k, b in zip((p, q, 100-s, 100-s),
                                                              (x, switch, err1, err2)))
        if weight == 0:
            continue
        y = x ^ switch
        table = (err1, err2)
        old, new = x ^ err1, y ^ err2
        if rival == "indexed":
            alt = (x ^ table[x], y ^ table[y])
        else:
            alt = (old, old)
        # Swapping the two iid error draws makes a distinct sampler of the same law.
        for c, (a, b) in zip(dist, ((old, new), alt, (x ^ err2, y ^ err1))):
            state = (x,y,a,b)
            c[tuple(state[i] for i in VIEWS[view])] += weight
    assert all(sum(d.values()) == DENOM for d in dist) and dist[0] == dist[2]
    return [(dist[0][k], dist[1][k]) for k in dist[0].keys() | dist[1].keys()]


def risks(pairs, prior):
    joint = [(f/DENOM*prior, g/DENOM*(1-prior)) for f, g in pairs]
    accuracy = 1 - sum(min(a,b) for a,b in joint)
    prob_variance = prior*(1-prior)
    entropy = -sum(p*math.log2(p) for p in (prior, 1-prior))
    squared = sum(a*b/(a+b) for a,b in joint)
    conditional = sum(v*math.log2((a+b)/v) for a,b in joint for v in (a,b) if v)
    fresh_only = sum(a for a,b in joint if not b)
    rival_only = sum(b for a,b in joint if not a)
    two = 1-sum(min(prior*f*h, (1-prior)*g*k) for f,g in pairs for h,k in pairs)/DENOM**2
    return [(accuracy, max(prior, 1-prior)), (prob_variance, squared),
            (entropy, conditional), (fresh_only, rival_only), (two, accuracy)]


def check():
    phases = set()
    questions = set()
    largest = 0
    limits = 0
    for file in sorted(DATA.glob("phases_*.tsv.gz")):
        with gzip.open(file, "rt") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                phase, node = int(row["phase"]), int(row["node"])
                assert phase not in phases and row["question"] not in questions
                phases.add(phase)
                questions.add(row["question"])
                if node == 1:
                    p, q, s = [round(float(row[k])*100) for k in ("p", "q", "s")]
                    view, rival = row["view"], row["rival"]
                    pairs = counts(p, q, s, view, rival)
                    checks = [risks(pairs, t) for t in PRIORS]
                    if view == "full":
                        c, t = s/100, q/100
                        discord = (1-t)*2*c*(1-c)
                        if rival == "frozen":
                            discord += t*(c*c+(1-c)**2)
                        assert abs(checks[0][0][0] - (1+discord)/2) < 1e-12
                        limits += 1
                ref = []
                for i, matrix in enumerate(checks):
                    a,b = matrix[node-1]
                    if not i:
                        ref.extend((("first", a), ("second", b)))
                    col = ("score","prior_20","prior_40","prior_60","prior_80")[i]
                    ref.append((col, a+b if node == 4 else a-b))
                res = max(abs(float(row[col])-want) for col,want in ref)
                a, b = checks[0][node-1]
                x, y, z = (float(row[k]) for k in ("chart_x","chart_y","chart_z"))
                res = max(res, abs(x/(1-z)-a), abs(y/(1-z)-b), abs(x*x+y*y+z*z-1))
                largest = max(largest, res)
    assert phases == set(range(65205,70205)) and limits == 250 and largest < 4e-11
    return dict(phases=len(phases), prior_checks=4*len(phases), full_view_formula_checks=limits,
                largest_release_rounding_or_numeric_error=largest)


if __name__ == "__main__":
    summary = check()
    (DATA / "verification.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(summary)

"""Measure the separation of two mean points and the distance to a constant-reading circle."""
import csv
import json
import math
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[2]


def lift(pair):
    a, b = pair
    den = 1 + a*a + b*b
    return 2*a/den, 2*b/den, (den-2)/den


def off_circle(start, end):
    k = start[1]
    _, y, z = lift(end)
    sine_latitude = (y + k*z) / math.hypot(1, k)
    return math.degrees(abs(math.asin(sine_latitude) - math.atan(k)))


def summarize():
    with (ROOT / "results/after_display/word_by_observer.tsv").open() as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r["experiment"] == "3"]
    assert len({r["observer"] for r in rows}) == len(rows) == 18
    def readings(condition):
        return [(float(r["exact_" + condition]), float(r["feat_acc_" + condition])) for r in rows]
    before, after = readings("unrelated"), readings("related")
    p, q = [tuple(map(mean, zip(*group))) for group in (before, after)]
    s, t = lift(p), lift(q)
    k = p[1]
    chord = math.dist(s, t)
    residual = t[1] + k*t[2] - k
    assert math.isclose(residual, (1-t[2])*(q[1]-k), abs_tol=1e-12)
    return dict(observers=len(rows), readings=["exact word accuracy", "letter-case accuracy"],
                unrelated=p, related=q, unrelated_sphere=s, related_sphere=t,
                group_mean_separation_deg=math.degrees(2*math.asin(chord/2)),
                group_mean_off_constant_b_deg=off_circle(p, q),
                group_mean_off_constant_Y_deg=math.degrees(abs(math.asin(t[1])-math.asin(s[1]))),
                median_observer_off_constant_b_deg=median(off_circle(x, y) for x, y in zip(before, after)))


if __name__ == "__main__":
    out = ROOT / "results/assistant_comparison/human_circle.json"
    out.write_text(json.dumps(summarize(), indent=2) + "\n")

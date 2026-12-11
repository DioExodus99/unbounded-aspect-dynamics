"""Evaluate the fixed excursion-duration sensitivity plan on released XTC files."""
import csv
import gzip
import sys
from pathlib import Path
from statistics import mean

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "results/matched_water"
OUT = ROOT / "results/question_audit"
sys.path.insert(0, str(ROOT / "reproducibility/matched_water"))
from extract_cases import trajectory

THRESHOLDS = {"any": 1, "half_ps": 3, "one_ps": 5, "two_ps": 9, "five_ps": 21}


def count(seed):
    frames, _ = trajectory(seed)
    totals = dict.fromkeys(["start_end_inside", "coarse", *THRESHOLDS], 0)
    with gzip.open(SOURCE / f"cases/{seed}.tsv.gz", "rt") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            origin = int(row["origin_ps"])
            if row["region"] != "shell" or origin > 50:
                continue
            ion, water = int(row["ion"]), int(row["water"])
            window = frames[origin * 4:origin * 4 + 201]
            delta = window[:, ion] - window[:, water]
            delta -= 2 * np.rint(delta / 2)
            outside = np.linalg.norm(delta, axis=1) > .32
            assert not outside[0]
            assert outside[-1] == bool(int(row["exit"]) & 16)
            if outside[-1]:
                continue
            totals["start_end_inside"] += 1
            coarse = outside[40:200:40].any()
            assert coarse == bool(int(row["coarse_return"]) & 16)
            assert outside.any() == bool(int(row["return_bits"]) & 16)
            totals["coarse"] += int(coarse)
            indices = np.flatnonzero(~outside)
            longest = int(np.diff(indices).max()) - 1
            for threshold, length in THRESHOLDS.items():
                totals[threshold] += int(longest >= length)
    return totals


def write(name, rows):
    with (OUT / name).open("w") as f:
        writer = csv.DictWriter(f, rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    with (SOURCE / "cadence_50ps.tsv").open() as f:
        original = list(csv.DictReader(f, delimiter="\t"))
    records = []
    for source in original[:-1]:
        counts = count(source["seed"])
        for new, old in (("any", "fine_returns"), ("coarse", "coarse_returns"), ("start_end_inside", "present_at_50ps")):
            assert counts[new] == int(source[old])
        records.append(dict(seed=source["seed"], **counts))
    rows = records + [dict(seed="pooled", **{key: sum(r[key] for r in records) for key in counts})]
    write("water_duration.tsv", rows)
    summaries = []
    for label, subset in [("all_four", records), *((f"omit_{r['seed']}", [x for x in records if x != r]) for r in records)]:
        def frac(key):
            return mean(r[key] / r["start_end_inside"] for r in subset)
        ratios = {key: round(frac(key), 8) for key in ["any", "coarse", *list(THRESHOLDS)[1:]]}
        summaries.append(dict(starts=label, **ratios, fine_minus_coarse=round(frac("any")-frac("coarse"), 8)))
    write("water_start_means.tsv", summaries)

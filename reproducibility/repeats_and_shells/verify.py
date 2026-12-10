"""Independent row-wise and water-ID-set checks for phases 55,201–55,204."""

import argparse
import hashlib
import json
from math import isclose, log, sqrt
from pathlib import Path
from statistics import mean, stdev

from mdtraj.formats import XTCTrajectoryFile
import numpy as np
import pandas as pd
from scipy.stats import t

ROOT = Path(__file__).resolve().parents[2]


def close(a, b):
    assert isclose(a, b, rel_tol=1e-12, abs_tol=1e-12), (a, b)


def inverse(point, a, b):
    x, y, z = point
    close(x * x + y * y + z * z, 1)
    close(x / (1 - z), a)
    close(y / (1 - z), b)


def verify_ratings(workbook, root):
    assert (
        hashlib.sha256(workbook.read_bytes()).hexdigest()
        == "1e86a4674524f4b67ad18dc223a9d2391b60202806546279dcc7e72d6a3130d5"
    )
    saved = json.loads(
        (root / "results/taste_branches/reference_ratings/scores.json").read_text()
    )
    table = pd.read_excel(workbook, sheet_name="3.1 Salty sensitive group", header=None)
    people = table[table.iloc[:, 0].astype(str).str.fullmatch(r"A\d+")]
    assert len(people) == people.iloc[:, 0].nunique() == 68
    missing = [0] * 4
    for label, pair in saved["bands"].items():
        low, high = [int(s[1:]) for s in label.split("-")]
        equal = changed = large = 0
        eligible_ids = set()
        per_person = []
        complete = 0
        for row in people.itertuples(index=False, name=None):
            scores = []
            for dose in range(low, high + 1):
                a, b, c, d = [
                    pd.to_numeric(row[dose + 10 * j], errors="coerce") for j in range(4)
                ]
                if (low, high) == (1, 8):
                    for j, v in enumerate((a, b, c, d)):
                        missing[j] += int(pd.isna(v))
                if pd.isna([a, b, c, d]).any():
                    continue
                complete += 1
                scores.append(
                    ((a - d) ** 2, ((a + b) / 2 - d) ** 2, ((a + b + c) / 3 - d) ** 2)
                )
                if isclose(a, b, abs_tol=1e-10, rel_tol=0):
                    eligible_ids.add(row[0])
                    equal += 1
                    changed += int(abs(d - a) > 1e-10)
                    large += int(abs(d - a) >= log(1.25) - 1e-10)
            if scores:
                per_person.append([mean(v) for v in zip(*scores)])
        f = pair["forecast"]
        assert [len(per_person), complete] == [f["people"], f["complete_cells"]]
        avg = [mean(v) for v in zip(*per_person)]
        for a, b in zip(avg, f["mse"]):
            close(a, b)
        for left, right in ((0, 1), (1, 2), (0, 2)):
            gains = [x[left] - x[right] for x in per_person]
            mid = mean(gains)
            width = t.ppf(0.975, len(gains) - 1) * stdev(gains) / sqrt(len(gains))
            item = f["differences"][f"{left+1}_to_{right+1}"]
            close(mid, item["gain"])
            close(mid - width, item["ci95"][0])
            close(mid + width, item["ci95"][1])
        inverse(f["sphere_mse_1_3"], avg[0], avg[2])
        item = pair["first_two_equal"]
        assert [equal, len(eligible_ids), changed, large] == [
            item[k] for k in ("eligible", "people", "any_change", "factor_1_25")
        ]
        for a, b in zip([changed / equal, large / equal], item["rates"]):
            close(a, b)
        inverse(item["sphere"], changed / equal, large / equal)
    assert missing == saved["nonfinite_by_series"]


def verify_waters(root):
    saved = json.loads(
        (root / "results/bridge_water/shell_identity/scores.json").read_text()
    )
    summed = np.zeros(7, int)
    keys = (
        "windows",
        "eligible",
        "equal_count",
        "changed_identities",
        "exact_set",
        "sampled_exit_return",
        "two_frame_exit_return",
    )
    seed_names = sorted(name for name in saved if name != "pooled")
    for name in [*seed_names, "pooled"]:
        row = saved[name]
        if name == "pooled":
            counts = summed
        else:
            directory = ROOT / "results/bridge_water/trajectories" / name
            atoms = json.loads((directory / "setup.json").read_text())["elements"]
            snapshots = []
            for path in sorted(directory.glob("*.xtc")):
                with XTCTrajectoryFile(str(path)) as f:
                    xyz, times, _, boxes = f.read()
                snapshots.extend(zip(times, xyz.astype(float), boxes.astype(float)))
            counts = np.zeros(7, int)
            for na in atoms["Na"]:
                sequence = []
                for step, (ts, xyz, box) in enumerate(snapshots):
                    close(ts, step * 0.25)
                    shift = xyz[atoms["O"]] - xyz[na]
                    width = box.diagonal()
                    wrapped = (shift + width / 2) % width - width / 2
                    inside = (wrapped**2).sum(axis=1) <= 0.32**2
                    sequence.append(set(np.asarray(atoms["O"])[inside].tolist()))
                for start in range(0, len(sequence) - 20, 20):
                    counts[0] += 1
                    first, last = sequence[start], sequence[start + 20]
                    if not first:
                        continue
                    counts[1] += 1
                    if len(first) != len(last):
                        continue
                    counts[2] += 1
                    if first != last:
                        counts[3] += 1
                        continue
                    counts[4] += 1
                    absent = [first - s for s in sequence[start + 1 : start + 20]]
                    counts[5] += int(any(absent))
                    counts[6] += int(any(a & b for a, b in zip(absent, absent[1:])))
            summed += counts
        assert counts.tolist() == [row[k] for k in keys]
        _, n, equal, changed, exact, one, two = counts
        close(row["changed_given_equal"], changed / equal)
        for a, b in zip([one / exact, two / exact], row["transient_rates"]):
            close(a, b)
        inverse(row["sphere_equal_count_set"], equal / n, exact / n)
        inverse(row["sphere_exit_return"], one / exact, two / exact)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workbook", type=Path)
    p.add_argument("output_root", type=Path)
    args = p.parse_args()
    verify_ratings(args.workbook, args.output_root)
    verify_waters(args.output_root)
    print(
        "Verified all four dose bands and four seeds, pooled counts, paired intervals and all 20 sphere inverses."
    )

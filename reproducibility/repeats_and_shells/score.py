"""Recalculate phases 55201–55204 from the workbook and shipped trajectories."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import openpyxl
from scipy.stats import t

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reproducibility/bridge_and_pungency"))
from episodes import NEW, load_frames, mic, verify_coordinates

WORKBOOK_SHA = "1e86a4674524f4b67ad18dc223a9d2391b60202806546279dcc7e72d6a3130d5"
SENSORY = Path("results/taste_branches/reference_ratings")
MOLECULAR = Path("results/bridge_water/shell_identity")
TOL = 1e-10


def chart(a, b):
    if a is None or b is None:
        return None
    d = 1 + a * a + b * b
    x, y, z = 2 * a / d, 2 * b / d, (d - 2) / d
    np.testing.assert_allclose(
        [x * x + y * y + z * z, x / (1 - z), y / (1 - z)], [1, a, b], rtol=0, atol=1e-12
    )
    return [x, y, z]


def predictions(ratings, complete):
    # Per-person losses average only over dose cells present in every series.
    prior_means = np.cumsum(ratings[:, :, :3], axis=2) / np.array([1, 2, 3])
    losses = (prior_means - ratings[:, :, 3, None]) ** 2
    n = complete.sum(axis=1)
    eligible = n > 0
    people = (
        np.where(complete[:, :, None], losses, 0).sum(axis=1)[eligible]
        / n[eligible, None]
    )
    means = people.mean(axis=0)
    comparisons = {}
    for a, b in [(0, 1), (1, 2), (0, 2)]:
        gain = people[:, a] - people[:, b]
        mean = float(gain.mean())
        half = float(
            t.ppf(0.975, len(gain) - 1) * gain.std(ddof=1) / np.sqrt(len(gain))
        )
        comparisons[f"{a+1}_to_{b+1}"] = dict(
            gain=mean, ci95=[mean - half, mean + half]
        )
    return dict(
        people=len(people),
        complete_cells=int(complete.sum()),
        mse=means.tolist(),
        differences=comparisons,
        sphere_mse_1_3=chart(means[0], means[2]),
    )


def conditional_ratings(ratings, complete):
    equal = complete & (np.abs(ratings[:, :, 0] - ratings[:, :, 1]) <= TOL)
    delta = np.abs(ratings[:, :, 3] - ratings[:, :, 0])
    n = int(equal.sum())
    changed = int(np.sum(equal & (delta > TOL)))
    large = int(np.sum(equal & (delta >= np.log(1.25) - TOL)))
    any_rate, large_rate = (changed / n, large / n) if n else (None, None)
    return dict(
        eligible=n,
        people=int(equal.any(axis=1).sum()),
        any_change=changed,
        factor_1_25=large,
        rates=[any_rate, large_rate],
        sphere=chart(any_rate, large_rate),
    )


def sensory(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != WORKBOOK_SHA:
        raise ValueError("Unexpected Zhang workbook")
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        rows = iter(book["3.1 Salty sensitive group"].values)
        series, doses = next(rows), next(rows)
        offsets = [1, 11, 21, 31]
        assert [series[i] for i in offsets] == ["1st", "2nd", "3rd", "4th"]
        assert all(
            list(doses[i : i + 8]) == [f"D{k}" for k in range(1, 9)] for i in offsets
        )
        people = {}
        for row in rows:
            if not isinstance(row[0], str) or not re.fullmatch(r"A\d+", row[0]):
                continue
            assert row[0] not in people
            values = [
                [v if isinstance(v, (int, float)) else np.nan for v in row[i : i + 8]]
                for i in offsets
            ]
            people[row[0]] = np.array(values).T
        ids = [f"A{i}" for i in range(1, 69)]
        assert set(people) == set(ids)
        data = np.stack([people[k] for k in ids])
    finally:
        book.close()
    bands = {}
    for start, end in ((0, 2), (2, 4), (4, 6), (6, 8), (0, 8)):
        arr = data[:, start:end, :]
        valid = np.isfinite(arr).all(axis=2)
        bands[f"D{start+1}-D{end}"] = dict(
            forecast=predictions(arr, valid),
            first_two_equal=conditional_ratings(arr, valid),
        )
    return dict(
        shape=list(data.shape),
        nonfinite_by_series=(~np.isfinite(data)).sum(axis=(0, 1)).tolist(),
        bands=bands,
    )


def shell_counts(seed):
    pos, lengths, atoms = load_frames(
        ROOT / "results/bridge_water/trajectories" / str(seed)
    )
    counts = np.zeros(7, dtype=int)
    for na in atoms["Na"]:
        disp = mic(pos[:, atoms["O"]] - pos[:, na, None], lengths[:, None, None])
        shell = np.linalg.norm(disp, axis=2) <= 0.32
        for f in range(0, 400, 20):
            start, end = shell[f], shell[f + 20]
            counts[0] += 1
            if not start.any():
                continue
            counts[1] += 1
            if start.sum() != end.sum():
                continue
            counts[2] += 1
            if not np.array_equal(start, end):
                counts[3] += 1
                continue
            counts[4] += 1
            absent = ~shell[f + 1 : f + 20, start]
            counts[5] += absent.any()
            counts[6] += np.any(absent[1:] & absent[:-1])
    return counts


def molecular():
    verify_coordinates()
    seeds = {str(seed): shell_counts(seed) for seed in NEW}
    seeds["pooled"] = np.sum(list(seeds.values()), axis=0)
    records = {}
    for key, count in seeds.items():
        all_windows, n, equal, changed, exact, one, two = map(int, count)
        assert (
            n
            and equal
            and exact
            and equal == exact + changed
            and two <= one <= exact <= n
        )
        records[key] = dict(
            windows=all_windows,
            eligible=n,
            equal_count=equal,
            changed_identities=changed,
            exact_set=exact,
            sampled_exit_return=one,
            two_frame_exit_return=two,
            changed_given_equal=changed / equal,
            transient_rates=[one / exact, two / exact],
            sphere_equal_count_set=chart(equal / n, exact / n),
            sphere_exit_return=chart(one / exact, two / exact),
        )
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument(
        "output_root",
        type=Path,
        help="results and category subdirectories will be created here",
    )
    args = parser.parse_args()
    for directory, result in [
        (SENSORY, sensory(args.workbook)),
        (MOLECULAR, molecular()),
    ]:
        destination = args.output_root / directory
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "scores.json").write_text(
            json.dumps(result, indent=2, allow_nan=False) + "\n"
        )


if __name__ == "__main__":
    main()

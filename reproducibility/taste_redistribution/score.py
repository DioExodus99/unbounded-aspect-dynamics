"""Analyze all equal-total, different-schedule recipe pairs in the gustometer archive."""

import argparse
import csv
from itertools import combinations, product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "taste_repeats"))
from analyze import fold_ids, sphere
from data import ATTR, RULES, PROGRAMS, profiles, programs, workbook

FIRST = 60205
CHANNELS = ATTR[:5]
WINDOWS = ("beginning", "middle", "finish", "anywhere")
NODES = (
    "Does the fraction selecting the label change from A to B?",
    "How often does the same person's report switch?",
    "Beyond the group rates, does matching people increase agreement?",
    "Can A help predict B for a held-out person?",
    "Would B help predict A for a held-out person?",
)


def inventory(traces):
    pairs = {}
    for a, b in combinations(sorted(PROGRAMS[:14]), 2):
        channels = {}
        moved = []
        changed = []
        for j, name in enumerate(CHANNELS):
            va, vb = traces[a][:, j], traces[b][:, j]
            totals = [float(x.sum()) for x in (va, vb)]
            seconds = np.flatnonzero(va != vb) + 1
            if len(seconds):
                changed.append(name)
                if totals[0] == totals[1]:
                    moved.append(name)
            channels[name] = dict(
                totals=totals,
                first_ten=[float(x[:10].sum()) for x in (va, vb)],
                changed_seconds=seconds.tolist(),
            )
        if moved:
            pairs[a, b] = dict(
                redistributed=moved,
                changed=changed,
                channels=channels,
                other_channels_fixed=len(changed) == 1,
            )
    assert (
        len(pairs) == 10 and sum(len(p["redistributed"]) for p in pairs.values()) == 12
    )
    return pairs


def heldout(source, target, folds):
    loss = np.full((len(target), 2), np.nan)
    for k in range(4):
        train = folds != k
        test = ~train
        if not train.any() or not test.any():
            continue
        baseline = (target[train].sum() + 1) / (train.sum() + 2)
        p = np.array(
            [
                (target[train & (source == j)].sum() + 4 * baseline)
                / (np.count_nonzero(train & (source == j)) + 4)
                for j in (0, 1)
            ]
        )
        loss[test, 0] = (baseline - target[test]) ** 2
        loss[test, 1] = (p[source[test]] - target[test]) ** 2
    return loss


def evaluate(a, b, ab, ba, mask):
    a, b = a[mask], b[mask]
    n = len(a)
    if n == 0:
        return [None] * 5, [0] * 4
    counts = np.bincount(2 * a + b, minlength=4).tolist()
    neither, only_b, only_a, both = counts
    same = neither + both
    agreement = None
    if n > 1:
        number_same_count = (n - a.sum()) * (n - b.sum()) + a.sum() * b.sum()
        agreement = (same / n, (number_same_count - same) / (n * (n - 1)))

    def losses(vals):
        valid = vals[mask]
        valid = valid[np.isfinite(valid).all(axis=1)]
        return tuple(valid.mean(axis=0)) if len(valid) else None

    return [
        (b.mean(), a.mean()),
        (only_b / n, only_a / n),
        agreement,
        losses(ab),
        losses(ba),
    ], counts


def native(node, components):
    if components is None:
        return None
    a, b = components
    return a + b if node == 1 else a - b


def paired_interval(a, b):
    v = b.astype(float) - a
    center = v.mean()
    half = t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))
    return [center - half, center + half]


def score(source, out):
    sheets = workbook(source)
    pairs = inventory(programs(sheets["Stimuli"]))
    methods, exclusions = profiles(sheets)
    arrays = [
        np.concatenate((v, v.max(axis=3, keepdims=True)), axis=3) for ids, v in methods
    ]
    out.mkdir(parents=True, exist_ok=True)
    all_rows = []
    summary = dict(
        pairs={a + "-" + b: r for (a, b), r in pairs.items()},
        panels={},
        excluded_live_trials_including_duplicate_presentations=exclusions,
    )
    cases = product(pairs, range(5), range(5), range(4))
    for pair, target, method, window in cases:
        ids = methods[method][0]
        recipe_indices = [PROGRAMS.index(s) for s in pair]
        matrix = arrays[method][:, recipe_indices, target, window]
        use = np.isfinite(matrix).all(axis=1)
        a, b = matrix[use].astype(int).T
        folds = fold_ids(ids)[use]
        ab, ba = heldout(a, b, folds), heldout(b, a, folds)
        masks = [np.ones(len(a), bool)] + [folds == k for k in range(4)]
        estimates = [evaluate(a, b, ab, ba, mask) for mask in masks]
        results, counts = estimates[0]
        start = FIRST + len(all_rows)
        for j, (stem, item) in enumerate(zip(NODES, results)):
            point = [None] * 3 if item is None else sphere(*item)
            if item is not None:
                np.testing.assert_allclose(np.dot(point, point), 1, atol=1e-12, rtol=0)
                np.testing.assert_allclose(
                    np.array(point[:2]) / (1 - point[2]), item, atol=1e-12, rtol=0
                )
            value = native(j, item)
            parent = (
                "55207",
                str(start),
                str(start + 1),
                str(start + 2),
                str(start + 3),
            )[j]
            row = dict(
                phase=start + j,
                parent=parent,
                A=pair[0],
                B=pair[1],
                redistributed=",".join(pairs[pair]["redistributed"]),
                target=CHANNELS[target],
                method=RULES[method],
                period=WINDOWS[window],
                node=j + 1,
                question=f"{stem} [{pair[0]} / {pair[1]}, {CHANNELS[target]}, {RULES[method]}, {WINDOWS[window]}]",
                people=len(a),
                neither=counts[0],
                only_B=counts[1],
                only_A=counts[2],
                both=counts[3],
                component_1=None if item is None else item[0],
                component_2=None if item is None else item[1],
                estimate=value,
                sphere_x=point[0],
                sphere_y=point[1],
                sphere_z=point[2],
            )
            for k in range(4):
                sub, cnt = estimates[k + 1]
                row[f"fold{k+1}"] = native(j, sub[j])
                row[f"n{k+1}"] = sum(cnt)
            all_rows.append(row)
        if pair == ("S12", "S13") and target == window == 0 and method in (0, 3, 4):
            delta = native(0, results[0])
            info = dict(
                phase=start,
                people=len(a),
                table_A_rows_B_columns=[counts[:2], counts[2:]],
                mean_a=a.mean(),
                mean_b=b.mean(),
                difference=delta,
                ci95=paired_interval(a, b),
                fold_differences=[native(0, v[0][0]) for v in estimates[1:]],
                forward_gain=native(3, results[3]),
                reverse_gain=native(4, results[4]),
            )
            summary["panels"][RULES[method]] = info
            if method == 0:
                summary["completion_range"] = [(delta - 1) / 2, (delta + 1) / 2]
                simple = sheets["RecognitionTask"]
                first_salt = (
                    simple[simple.Stimulus == "Salty"]
                    .drop_duplicates("Consumer")
                    .set_index("Consumer")
                )
                flag = np.array(
                    [
                        (
                            int(
                                first_salt.loc[p, "Result"]
                                in (
                                    "Identified_Exact_Unique",
                                    "Identified_Exact_NotUnique",
                                )
                            )
                            if p in first_salt.index
                            else -1
                        )
                        for p in np.asarray(ids)[use]
                    ]
                )
                summary["recognition_split"] = {}
                for key, code in (("named", 1), ("other", 0), ("unexposed", -1)):
                    selection = flag == code
                    summary["recognition_split"][key] = dict(
                        n=int(selection.sum()),
                        selected_A=int(a[selection].sum()),
                        selected_B=int(b[selection].sum()),
                    )
    assert len(all_rows) == len({r["question"] for r in all_rows}) == 5000
    summary["supported_phases"] = sum(r["estimate"] is not None for r in all_rows)
    summary["supported_fold_checks"] = sum(
        r[f"fold{k}"] is not None for r in all_rows for k in range(1, 5)
    )
    for offset in range(0, 5000, 250):
        chunk = all_rows[offset : offset + 250]
        path = out / f"phases_{chunk[0]['phase']}_{chunk[-1]['phase']}.tsv"
        with path.open("w") as f:
            w = csv.DictWriter(
                f, fieldnames=chunk[0], delimiter="\t", lineterminator="\n"
            )
            w.writeheader()
            for row in chunk:
                w.writerow(
                    {
                        k: (
                            "NA"
                            if v is None
                            else (
                                format(v, ".13g")
                                if isinstance(v, (float, np.floating))
                                else v
                            )
                        )
                        for k, v in row.items()
                    }
                )
    (out / "summary.json").write_text(
        json.dumps(summary, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workbook", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    score(args.workbook, args.output)

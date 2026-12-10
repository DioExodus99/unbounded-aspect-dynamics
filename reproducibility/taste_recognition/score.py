"""Score the registered recognition-to-mixture questions on participant-matched records."""

import argparse
import csv
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "taste_repeats"))
from analyze import fold_ids, sphere
from data import ATTR, RULES, profiles, programs, workbook

FIRST = 55205
LABELS = ATTR[:5]
WINDOWS = ("beginning", "middle", "finish", "anywhere")
RECOGNITION = ("exact-mentioned", "exact-only")
STEMS = (
    "When programmed, do recognizers select the label more often?",
    "Without that programmed ingredient, do recognizers still select the label more often?",
    "Does recognizing the simple item improve the present-minus-absent contrast?",
    "Can the simple item improve recipe-only forecasts for unseen tasters?",
    "Beyond other-item naming, does this item improve held-out forecasts?",
)
EXACT = {"Identified_Exact_Unique", "Identified_Exact_NotUnique"}
ALL_CODES = EXACT | {
    "NotIdentified",
    "Identified_Approximate_Unique",
    "Identified_Approximate_NotUnique",
}


def mean_rows(values):
    counts = np.isfinite(values).sum(axis=1)
    return np.divide(
        np.nansum(values, axis=1),
        counts,
        out=np.full(len(counts), np.nan),
        where=counts > 0,
    )


def features(simple, ids, cue, strict):
    accepted = {"Identified_Exact_Unique"} if strict else EXACT
    records = []
    for person in ids:
        trials = simple.loc[simple.Consumer == person]
        assert len(trials) == 4 and set(trials.Result) <= ALL_CODES
        selected = trials[trials.Stimulus == cue]
        other = trials[trials.Stimulus != cue]
        recognized = selected.iloc[0].Result in accepted if len(selected) else -1
        general = int(other.Result.isin(accepted).mean() >= 0.5) if len(other) else -1
        records.append((recognized, general, len(selected)))
    return np.asarray(records, dtype=int).T


def contrast(values, cue, use):
    pos = values[use & (cue == 1) & np.isfinite(values)]
    neg = values[use & (cue == 0) & np.isfinite(values)]
    if len(pos) and len(neg):
        return float(pos.mean()), float(neg.mean()), len(pos), len(neg)
    return None, None, len(pos), len(neg)


def welch(values, cue, use):
    a, b, na, nb = contrast(values, cue, use)
    if min(na, nb) < 2:
        return None
    groups = [values[use & (cue == label) & np.isfinite(values)] for label in (1, 0)]
    va, vb = (g.var(ddof=1) / len(g) for g in groups)
    if va + vb == 0:
        return [a - b, a - b]
    df = (va + vb) ** 2 / (va**2 / (na - 1) + vb**2 / (nb - 1))
    half = stats.t.ppf(0.975, df) * np.sqrt(va + vb)
    return [float(a - b - half), float(a - b + half)]


def forecasts(y, cue, other, fold, adjusted):
    eligible = (
        (cue >= 0) & ((other >= 0) if adjusted else True) & np.isfinite(y).any(axis=1)
    )
    baseline = np.full(len(y), np.nan)
    added = np.full(len(y), np.nan)

    def probability(selected, prior, weight):
        return (np.nansum(y[selected], axis=0) + weight * prior) / (
            np.isfinite(y[selected]).sum(axis=0) + weight
        )

    for k in range(4):
        train, test = eligible & (fold != k), eligible & (fold == k)
        if not test.any() or len(np.unique(cue[train])) != 2:
            continue
        recipe = probability(train, 0.5, 2)
        for group in ([0, 1] if adjusted else [None]):
            cell = np.ones(len(y), bool) if group is None else (other == group)
            parent = recipe if group is None else probability(train & cell, recipe, 4)
            for label in (0, 1):
                select = cell & (cue == label)
                use = test & select
                child = probability(train & select, parent, 4)
                baseline[use] = mean_rows((y[use] - parent) ** 2)
                added[use] = mean_rows((y[use] - child) ** 2)
    return baseline, added


def aggregate_losses(loss, cue, use):
    first, second = loss
    eligible = use & np.isfinite(first) & np.isfinite(second)
    pos, neg = (int(np.sum(eligible & (cue == l))) for l in (1, 0))
    if eligible.any():
        return float(first[eligible].mean()), float(second[eligible].mean()), pos, neg
    return None, None, pos, neg


def score(source, output):
    sheets = workbook(source)
    methods, exclusions = profiles(sheets)
    physical = np.stack(list(programs(sheets["Stimuli"]).values())[:14]).reshape(
        14, 3, 10, 5
    )
    presence = (physical > 0).any(axis=2).transpose(0, 2, 1)
    presence = np.concatenate([presence, presence.any(axis=2, keepdims=True)], axis=2)
    panels = [
        np.concatenate(
            [a[:, :14, :5], a[:, :14, :5].max(axis=3, keepdims=True)], axis=3
        )
        for _, a in methods
    ]
    feature_cache = {}
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    summary = {
        "malformed_live_trials_including_duplicates": exclusions,
        "panels": {},
        "primary": {},
        "sources": {
            "mixture_workbook_sha256": "446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3"
        },
    }
    cases = product(range(5), range(2), range(5), range(5), range(4))
    for cue_id, strict, target, rule, window in cases:
        ids = methods[rule][0]
        fold = fold_ids(ids)
        key = (cue_id, strict, rule)
        if key not in feature_cache:
            feature_cache[key] = features(
                sheets["RecognitionTask"], ids, LABELS[cue_id], strict
            )
        cue, other, times = feature_cache[key]
        y = panels[rule][:, :, target, window]
        on = presence[:, target, window]
        positive, negative = mean_rows(y[:, on]), mean_rows(y[:, ~on])
        net = positive - negative
        scores = (positive, negative, net)
        losses = [
            forecasts(y, cue, other, fold, adjusted) for adjusted in (False, True)
        ]
        full = np.ones(len(ids), bool)
        masks = [full] + [fold == k for k in range(4)]
        first = FIRST + len(rows)
        compare = []
        for node in range(5):
            estimates = []
            for use in masks:
                item = (
                    contrast(scores[node], cue, use)
                    if node < 3
                    else aggregate_losses(losses[node - 3], cue, use)
                )
                estimates.append(item)
            a, b, n1, n0 = estimates[0]
            delta = None if a is None else a - b
            point = (None,) * 3 if delta is None else sphere(a, b)
            if delta is not None:
                np.testing.assert_allclose(
                    sum(v * v for v in point), 1, rtol=0, atol=1e-12
                )
                np.testing.assert_allclose(
                    [point[0] / (1 - point[2]), point[1] / (1 - point[2])],
                    [a, b],
                    rtol=0,
                    atol=1e-12,
                )
            label = (
                "unsupported"
                if delta is None
                else (
                    "positive"
                    if delta > 1e-12
                    else "negative" if delta < -1e-12 else "tie"
                )
            )
            parent = ("55202", "55202", f"{first},{first+1}", "55202", str(first + 3))[
                node
            ]
            row = dict(
                phase=first + node,
                parents=parent,
                cue=LABELS[cue_id],
                recognition=RECOGNITION[strict],
                target=LABELS[target],
                method=RULES[rule],
                window=WINDOWS[window],
                node=node + 1,
                question=f"{STEMS[node]} [{LABELS[cue_id]}, {RECOGNITION[strict]} → {LABELS[target]}, {RULES[rule]}, {WINDOWS[window]}]",
                n_rec=n1,
                n_other=n0,
                recipes_present=int(on.sum()),
                recipes_absent=int((~on).sum()),
                component_a=a,
                component_b=b,
                estimate=delta,
                result=label,
                sphere_x=point[0],
                sphere_y=point[1],
                sphere_z=point[2],
            )
            for k, (fa, fb, nr, no) in enumerate(estimates[1:], 1):
                row[f"fold{k}_estimate"] = None if fa is None else fa - fb
                row[f"fold{k}_n_rec"], row[f"fold{k}_n_other"] = nr, no
            rows.append(row)
            compare.append(
                {
                    k: row[k]
                    for k in (
                        "phase",
                        "component_a",
                        "component_b",
                        "estimate",
                        "n_rec",
                        "n_other",
                    )
                }
            )
        if cue_id == strict == target == window == 0 and rule in (0, 3, 4):
            data = dict(
                phases=compare,
                interval=welch(net, cue, full),
                people_in_panel=len(ids),
                cue_tested=int((times > 0).sum()),
                once=int((times == 1).sum()),
                recipes_present=int(on.sum()),
                recipes_absent=int((~on).sum()),
            )
            summary["panels"][RULES[rule]] = data
            if rule == 0:
                a, b, na, nb = contrast(net, cue, times == 1)
                summary["primary"] = dict(
                    data,
                    once_only={
                        "recognized": na,
                        "other": nb,
                        "estimate": None if a is None else a - b,
                        "interval": welch(net, cue, times == 1),
                    },
                )
    assert len(rows) == 5000 and len({r["question"] for r in rows}) == 5000
    for i in range(0, 5000, 250):
        page = rows[i : i + 250]
        with (output / f"phases_{page[0]['phase']}_{page[-1]['phase']}.tsv").open(
            "w"
        ) as out:
            writer = csv.DictWriter(
                out, fieldnames=rows[0], delimiter="\t", lineterminator="\n"
            )
            writer.writeheader()
            for row in page:
                writer.writerow(
                    {
                        k: (
                            "NA"
                            if v is None
                            else format(v, ".13g") if isinstance(v, float) else v
                        )
                        for k, v in row.items()
                    }
                )
    summary["phase_count"] = len(rows)
    summary["supported_phases"] = sum(r["estimate"] is not None for r in rows)
    summary["supported_checks"] = sum(
        r[f"fold{k}_estimate"] is not None for r in rows for k in range(1, 5)
    )
    (output / "summary.json").write_text(
        json.dumps(summary, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    score(args.workbook, args.output)

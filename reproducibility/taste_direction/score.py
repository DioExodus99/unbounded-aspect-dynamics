"""Score all directed first-to-repeat questions registered in PROTOCOL.md."""
import argparse
import csv
import json
import sys
from collections import Counter
from itertools import permutations, product
from pathlib import Path

import numpy as np
from scipy.stats import t

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "taste_repeats"))
from analyze import fold_ids, sphere
from data import ATTR, PROGRAMS, RECIPES, RULES, profiles, programs, workbook

START = 50201
LABELS = ATTR[:5]
PERIODS = ("beginning", "middle", "finish", "any period")
PAIRS = list(product(range(3), repeat=2)) + [(3, 3)]
CASES = list(product(RECIPES, range(5), range(5), range(5), PAIRS))
PHASE = {case: START + i for i, case in enumerate(CASES)}
# Within each time-pair family, vary the opener and the periods being asked about.
STEMS = (
    "Does {x} help forecast {y}?", "Can {x} improve the estimate of {y}?",
    "Will knowing {x} reduce error for {y}?", "Would adding {x} help estimate {y}?",
    "Might {x} carry information about {y}?", "Could {x} sharpen the forecast for {y}?",
    "Is {y} easier to forecast given {x}?", "How much does {x} help forecast {y}?",
    "What does {x} add to the estimate of {y}?", "Across periods, does {x} help forecast {y}?"
)


def reverse(case):
    recipe, rule, cue, target, (a, b) = case
    return recipe, rule, target, cue, (b, a)


def prompt(case):
    recipe, rule, cue, target, periods = case
    a, b = periods
    x = f"first {LABELS[cue]} ({PERIODS[a]})"
    y = f"repeat {LABELS[target]} ({PERIODS[b]})"
    return STEMS[PAIRS.index(periods)].format(x=x, y=y) + f" [{recipe}, {RULES[rule]}]"


def predict(x, z, y, folds, redundant):
    """Predict unseen people. z is their first report on the target descriptor."""
    losses = np.full((len(y), 4), np.nan)
    for k in np.unique(folds):
        tr, te = folds != k, folds == k
        if not tr.any():
            continue
        m = (1 + y[tr].sum()) / (2 + tr.sum())
        def smooth(key, size, prior):
            n = np.bincount(key[tr], minlength=size)
            yes = np.bincount(key[tr], weights=y[tr], minlength=size)
            return (yes + 4 * prior) / (n + 4)
        px = smooth(x, 2, m)[x[te]]
        pz = smooth(z, 2, m)
        joint = 2*z + x
        full = pz[z[te]] if redundant else smooth(joint, 4, np.repeat(pz, 2))[joint[te]]
        preds = np.stack((np.full(te.sum(), m), px, pz[z[te]], full), axis=1)
        losses[te] = (preds - y[te, None])**2
    return losses


def build_arrays(sheets):
    programs(sheets["Stimuli"])  # includes equality checks on all repeated physical programs
    panels, exclusions = profiles(sheets)
    arrays = {}
    for i, (ids, data) in enumerate(panels):
        four = data[:, :, :5, :]
        extended = np.concatenate((four, np.max(four, axis=-1, keepdims=True)), axis=-1)
        for r in RECIPES:
            arrays[r, i] = (extended[:, PROGRAMS.index(r)], extended[:, PROGRAMS.index(r+"_2")], fold_ids(ids))
    return arrays, exclusions


def extract(arrays, case):
    recipe, rule, cue, target, (a, b) = case
    first, repeat, folds = arrays[recipe, rule]
    cols = np.stack((first[:, cue, a], first[:, target, a], repeat[:, target, b]), axis=1)
    good = np.isfinite(cols).all(axis=1)
    return (*cols[good].astype(int).T, folds[good])


def classify(x):
    return "forecast improved" if x > 1e-12 else "forecast worsened" if x < -1e-12 else "tie"


def summarize_case(arrays, case):
    x, z, y, folds = extract(arrays, case)
    n = len(x)
    # Pinned data have complete pairs in all four recipes. Fail closed on a coverage change.
    if n < 2 or set(folds) != set(range(4)):
        raise ValueError(f"Review missing coverage in phase {PHASE[case]}")
    losses = predict(x, z, y, folds, case[2] == case[3])
    mean = losses.mean(axis=0)
    gain = losses[:, 2] - losses[:, 3]
    neither, only_y, only_x, both = map(int, np.bincount(2*x + y, minlength=4))
    a, b = x.mean(), y.mean()
    other_joint = (int(x.sum())*int(y.sum())-both)/(n*(n-1))
    recipe, rule, cue, target, (i, j) = case
    row = dict(phase=PHASE[case], question=prompt(case), recipe=recipe, rule=RULES[rule],
               cue=LABELS[cue], target=LABELS[target], source_period=PERIODS[i], repeat_period=PERIODS[j],
               people=n, neither=neither, target_only=only_y, cue_only=only_x, both=both,
               cue_rate=a, target_rate=b, marginal_loss=mean[0], cue_loss=mean[1],
               own_target_loss=mean[2], augmented_loss=mean[3], cue_gain=mean[0]-mean[1],
               added_gain=gain.mean(), same_person_joint_excess=both/n-other_joint,
               reverse_phase=PHASE[reverse(case)], conclusion=classify(gain.mean()))
    row.update(zip(("sphere_x","sphere_y","sphere_z"), sphere(a,b)))
    row.update({f"fold_{k+1}_gain":gain[folds==k].mean() for k in range(4)})
    return row


def primary(arrays):
    cases = [(r, 0, 1, 0, (2, 0)) for r in RECIPES]
    def pool(skip):
        sides = []
        for chosen in (cases, [reverse(c) for c in cases]):
            per_recipe = []
            for case in chosen:
                x, z, y, fold = extract(arrays, case)
                assert len(y) == 49  # complete people in identical order across recipes
                use = np.arange(len(y)) != skip
                loss = predict(x[use], z[use], y[use], fold[use], False)
                per_recipe.append(loss[:, [2, 3]])
            sides.append(np.mean(per_recipe, axis=0))
        return np.stack(sides)
    whole = pool(-1)
    def gains(loss):
        f, r = (loss[:,:,0] - loss[:,:,1]).mean(axis=1)
        return np.array([f, r, f-r])
    estimate = gains(whole)
    deletions = np.stack([gains(pool(i)) for i in range(49)])
    margin = t.ppf(.975, 48) * np.sqrt(48/49 * ((deletions-deletions.mean(axis=0))**2).sum(axis=0))
    names = ("sweet_finish_to_salty_beginning", "salty_beginning_to_sweet_finish", "forward_minus_reverse")
    out = {k:dict(gain=v, interval=[v-m, v+m]) for k,v,m in zip(names, estimate, margin)}
    for i, chosen in enumerate((cases, [reverse(c) for c in cases])):
        out[names[i]].update(baseline_loss=whole[i,:,0].mean(), augmented_loss=whole[i,:,1].mean(),
                             phases=[PHASE[c] for c in chosen])
    return out


def write_table(rows, path):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v, ".12g") if isinstance(v, (np.floating,float)) else v for k,v in row.items()})


def analyze(path, out):
    arrays, exclusions = build_arrays(workbook(path))
    rows = [summarize_case(arrays, case) for case in CASES]
    assert len({r['question'] for r in rows}) == len(rows) == 5000
    for row in rows:
        other = rows[row["reverse_phase"]-START]
        assert other["reverse_phase"] == row["phase"]
        row["reverse_added_gain"] = other["added_gain"]
    out.mkdir(parents=True, exist_ok=True)
    # One Excel/GitHub-readable table per recipe and rule (250 phases).
    for start in range(0, len(rows), 250):
        group = rows[start:start+250]
        write_table(group, out/f"phases_{group[0]['phase']}_{group[-1]['phase']}.tsv")
    off = [r for r in rows if r["cue"] != r["target"]]
    summary = dict(first=START, last=rows[-1]["phase"], phases=len(rows), checks=4*len(rows),
                   cross_descriptor=dict(Counter(r["conclusion"] for r in off)), identical_descriptor=len(rows)-len(off),
                   primary=primary(arrays), panels=[len(arrays[RECIPES[0],i][2]) for i in range(5)],
                   excluded_live_trials_outside_these_pairs=exclusions)
    # Publish aggregate counts, not row-level exclusion identifiers.
    summary["excluded_live_trials_outside_these_pairs"] = {k:len(v) for k,v in exclusions.items()}
    (out/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    words = "can sweetness predict saltiness".split()
    (out/"word_orders.txt").write_text("".join(" ".join(p)+"\n" for p in permutations(sorted(words))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    analyze(args.workbook, args.output)

"""Look up one phase with its four participant checks and eight perspectives."""

import argparse
import csv
from pathlib import Path

FIRST = 55205
DEFAULT = Path(__file__).resolve().parents[2] / "results/taste_branches/recognition"
NEED = (
    "At least one program-positive trial and both recognition groups.",
    "At least one program-negative trial and both recognition groups.",
    "Each person must have both program conditions, and both recognition groups must exist.",
    "Hold out a person with an eligible trial and train on both recognition groups.",
    "The prediction branch also requires performance on a different simple item.",
)


def explain(row):
    node = int(row["node"])
    a, b = row["component_a"], row["component_b"]
    metric = (
        "recognizers minus other tasters"
        if node <= 3
        else "baseline minus augmented Brier loss"
    )
    group = f"{row['n_rec']} recognizers and {row['n_other']} others contributed"
    status = row["result"]
    if status == "unsupported":
        reason = (
            "the two recognition groups could not be compared"
            if node <= 3
            else "no held-out predictions had both cue groups in training"
        )
    elif node <= 3:
        reason = f"the {metric} estimate is {row['estimate']}"
    else:
        reason = f"the held-out gain is {row['estimate']}"
    lines = [
        f"Phase {row['phase']} · {row['question']}",
        f"Parents {row['parents']}. Prerequisite: {NEED[node-1]}",
        f"Result: {status}; {reason}. Components: {a}, {b}.",
        f"Who? {group}; prior simple-item exposure is required.",
        f"What? {row['cue']} simple naming ({row['recognition']}) and mixture label {row['target']}.",
        f"Where? Of 14 recipes, {row['recipes_present']} have the ingredient in the specified pump window and {row['recipes_absent']} do not.",
        "Why? Test whether performance on a simple example carries to a more complex report.",
        f"When? Window: {row['window']}; measurement: {row['method']}. Pump seconds and reported periods use different clocks.",
        f"How? Native units: {metric}. Spherical point: ({row['sphere_x']}, {row['sphere_y']}, {row['sphere_z']}).",
        f"If the prerequisite fails? Keep the result undefined. Four checks follow.",
    ]
    for k in range(1, 5):
        estimate = row[f"fold{k}_estimate"]
        detail = (
            f"{row[f'fold{k}_n_rec']} recognizers, {row[f'fold{k}_n_other']} others"
        )
        if estimate == "NA":
            detail += (
                ", missing comparison group or condition"
                if node <= 3
                else ", no eligible held-out prediction"
            )
        lines.append(f"  Fold {k}: {estimate} ({detail})")
    lines.append(
        "Can it guide a new pilot? Only the prespecified primary contrast gets the main interval decision. A new panel and direct salt timing remain open."
    )
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", type=int)
    parser.add_argument("--directory", type=Path, default=DEFAULT)
    args = parser.parse_args()
    if not FIRST <= args.phase < FIRST + 5000:
        parser.error("phase must be 55205 through 60204")
    start = FIRST + (args.phase - FIRST) // 250 * 250
    with (args.directory / f"phases_{start}_{start+249}.tsv").open() as src:
        row = next(
            r
            for r in csv.DictReader(src, delimiter="\t")
            if int(r["phase"]) == args.phase
        )
    print(explain(row))

"""Read the question, branches, four checks and standpoints for any phase in this batch."""

import argparse
import csv
import json
from pathlib import Path

START = 60205
DEFAULT = Path(__file__).resolve().parents[2] / "results/taste_branches/redistribution"
DECISION = (
    "Compare the net report-rate change with the individual switches in the next phase.",
    "The next branch asks if the same-person pairing matters beyond the marginal rates.",
    "Agreement can justify asking if a first report carries information into held-out predictions.",
    "Reverse the roles in the next phase. Training must use other people.",
    "Compare the two forecast directions with their baselines. New tasters and new recipes would test transfer.",
)


def card(r, details):
    j = int(r["node"]) - 1
    name = f"{r['A']}-{r['B']}"
    same = details["pairs"][name]["other_channels_fixed"]
    operation = "sum" if j == 1 else "first minus second"
    value = float(r["estimate"])
    direction = (
        "a tie" if abs(value) <= 1e-12 else ("positive" if value > 0 else "negative")
    )
    native = (
        "B report rate and A report rate",
        "B-only and A-only fractions",
        "matched and different-person agreement",
        "recipe-B baseline and A-conditioned prediction loss",
        "recipe-A baseline and B-conditioned prediction loss",
    )[j]
    return "\n".join(
        (
            f"Phase {r['phase']}: {r['question']}",
            f"Parent {r['parent']}. Open because {name} redistributes {r['redistributed']} at fixed total and {r['people']} people gave usable reports on both.",
            f"Answer: {r['estimate']} ({operation} of {native}: {r['component_1']}, {r['component_2']}); the result is {direction}.",
            "Four participant checks: "
            + ", ".join(f"{r[f'fold{k}']} (n={r[f'n{k}']})" for k in range(1, 5)),
            f"Who (taster)? Each person contributed paired {r['target']} selections using {r['method']}.",
            f"What (four possible records)? Neither {r['neither']}, B only {r['only_B']}, A only {r['only_A']}, both {r['both']}.",
            f"Where (pump operator)? Across A and B these physical channels changed: {', '.join(details['pairs'][name]['changed'])}.",
            f"When (person reading the clock)? The report concerns {r['period']}; the pump clock and the participant's report use different time definitions.",
            "Why (a skeptical observer)? Different selections could arise from the recipe background, serving order or reporting method.",
            f"How (a reader who never tasted it)? Check the paired counts and the four folds. Spherical coordinates: ({r['sphere_x']}, {r['sphere_y']}, {r['sphere_z']}).",
            f"If the ingredients traded backgrounds? Exact control over the other channels in this archived pair: {same}. A crossed test would order the unknown alternatives.",
            f"Can we go further? {DECISION[j]}",
        )
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("phase", type=int)
    p.add_argument("--directory", type=Path, default=DEFAULT)
    args = p.parse_args()
    if not START <= args.phase < START + 5000:
        p.error("phase must be 60205 through 65204")
    first = START + 250 * ((args.phase - START) // 250)
    with (args.directory / f"phases_{first}_{first+249}.tsv").open() as f:
        row = next(
            r
            for r in csv.DictReader(f, delimiter="\t")
            if int(r["phase"]) == args.phase
        )
    print(card(row, json.loads((args.directory / "summary.json").read_text())))

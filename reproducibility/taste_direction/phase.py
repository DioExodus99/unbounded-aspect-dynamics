"""Read one published phase, including its prerequisite, checks, and eight perspectives."""
import argparse
import csv
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[2] / "results/taste_branches/direction"


def card(row):
    r = row
    def num(key):
        return f"{float(r[key]):+.6f}"
    timing = ("periods named retrospectively after tasting" if r["rule"].startswith("recalled")
              else "thirds of each participant's live reporting interval")
    comparator = ("The cue duplicates the target descriptor. The adjusted forecasts coincide by construction."
                  if r["cue"] == r["target"] else
                  "This is a descriptive cell. The primary pooled interval governs the main decision.")
    return "\n".join((
        f"Phase {r['phase']} | {r['question']}",
        "Parent: Can a first-tasting report help forecast the same person's report on an identical repeat?",
        f"Open because {r['recipe']} repeats all five programmed channels and {r['people']} people have paired reports.",
        f"1. Cue vs marginal, held-out Brier gain {num('cue_gain')}.",
        f"2. Cue beyond the original target report, held-out Brier gain {num('added_gain')}.",
        f"3. Same-person joint selection minus every distinct-person pairing {num('same_person_joint_excess')}.",
        f"4. Swap endpoints, keep original before repeat: phase {r['reverse_phase']}, adjusted gain {num('reverse_added_gain')}.",
        f"Who? The {r['people']} eligible people in this panel, held out by person.",
        f"What? Predict repeat {r['target']} from original {r['cue']}.",
        f"Where? Recipe {r['recipe']}, rule {r['rule']}, using paired workbook reports.",
        "Why? The identical program allows a comparison of what people report across presentations.",
        f"When? First {r['source_period']} to repeat {r['repeat_period']}, using {timing}.",
        f"How? Four held-out fold gains: {', '.join(num(f'fold_{k}_gain') for k in range(1,5))}.",
        f"If the roles swap? The forward and reverse gains are {num('added_gain')} and {num('reverse_added_gain')}.",
        f"Can we use this clue? In this cell the adjusted {r['conclusion']}. {comparator}",
        f"Ordinary marginal rates: {r['cue_rate']}, {r['target_rate']}. Direct sphere coordinates: "
        f"({r['sphere_x']}, {r['sphere_y']}, {r['sphere_z']}).",
        "Next: compare the linked reverse phase. For an independent test, new people and counterbalanced presentations are needed."
    ))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("phase", type=int)
    p.add_argument("--directory", type=Path, default=DEFAULT)
    args = p.parse_args()
    if not 50201 <= args.phase <= 55200:
        p.error("phase must be between 50201 and 55200")
    first = 50201 + (args.phase-50201)//250*250
    with (args.directory/f"phases_{first}_{first+249}.tsv").open() as f:
        row = next(r for r in csv.DictReader(f, delimiter="\t") if int(r["phase"])==args.phase)
    print(card(row))

"""Print one numbered phase with its four checks and eight project questions."""
import argparse
import csv
import gzip
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[2] / "results/taste_signal"
DESCRIPTIONS = {
    "all_cues": "all three within-person cue contrasts",
    "regular_minus_unlabeled": "regular-package minus unlabeled",
    "reduced_minus_unlabeled": "reduced-package minus unlabeled",
    "regular_minus_reduced": "regular-package minus reduced-package",
    "paired_vs_rotated": "correct assignment versus two cyclic reassignments across cues",
}


def show(phase, directory=RESULTS):
    if not 36173 <= phase <= 46172:
        raise ValueError("The phase must be in the interval 36173–46172.")
    with gzip.open(directory / "phases.tsv.gz", "rt") as handle:
        r = next(row for row in csv.DictReader(handle, delimiter="\t") if int(row["phase"]) == phase)
    outcome = r["report"].lower()
    node = DESCRIPTIONS[r["node"]]
    comparator = "rotated signal assignment" if r["node"] == "paired_vs_rotated" else "cue, order and prior-trial context"
    n = sum(int(r[f"people_fold_{f}"]) for f in range(1, 5))
    print(f"Phase {phase} | {r['formulation']} {r['soup'].lower()} soup | {outcome}")
    print(f"Who supplied this comparison? {n} eligible participants, each held out once.")
    print(f"What was predicted? A change in the same person's 1–7 {outcome} rating, using {node}.")
    print(f"Where was the signal recorded? Lateral scalp fNIRS, using {r['signal']} in Experiment 2.")
    print("Why compare within a recipe? It holds the nominal formulation and the person fixed.")
    print("When? The hemoglobin estimate covers the cue and tasting task. People rated after recording.")
    print(f"How was the prediction scored? {r['encoding']} against {comparator}, in squared rating points.")
    print(f"If this information helps, how should the error change? Reference minus fitted error should be positive.")
    print(f"Can it improve held-out prediction here? Mean improvement {float(r['gain']):+.5f}; fold signs {r['fold_signs']}.")
    for f in range(1, 5):
        print(f"  Fold {f}: {r[f'people_fold_{f}']} people, reference {r[f'reference_mse_fold_{f}']}, "
              f"fitted {r[f'signal_mse_fold_{f}']}, difference {r[f'gain_fold_{f}']}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", type=int)
    show(parser.parse_args().phase)

"""Cross-tabulate reported visibility and interval choice in the Phase 350 human study."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from perspective_mask import trials


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase350_sources", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    all_trials = trials(args.phase350_sources)
    paired = all_trials[all_trials.task.isin(["a", "c"])].dropna(subset=["pas"]).copy()
    paired["pas"] = paired.pas.astype(int)
    assert len(paired) == 6079 and paired.person.nunique() == 20
    grouped = paired.groupby(["task", "pas"])
    summary = grouped.correct.agg(trials="count", correct="sum", pooled_fraction="mean")
    individual = paired.groupby(["task", "pas", "person"]).correct.mean().groupby(["task", "pas"])
    summary["people_with_trials"] = individual.size()
    summary["equal_contributor_fraction"] = individual.mean()
    summary.to_csv(args.output, sep="\t", lineterminator="\n")


if __name__ == "__main__":
    main()

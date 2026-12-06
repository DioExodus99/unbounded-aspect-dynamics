"""Recompute Phase 53 from Experiment 2's published choice proportions."""

import json
from fractions import Fraction

SOURCE = "https://pmc.ncbi.nlm.nih.gov/articles/PMC6941356/"
PARTICIPANTS = 88
TRANSITION = "0.4659"
CONTROL = "0.0795"


def recover_count(published, total):
    """Find all integer counts whose fraction rounds to the printed value."""
    digits = len(published.split(".")[1])
    target = Fraction(published)
    matches = [
        count for count in range(total + 1)
        if round(Fraction(count, total), digits) == target
    ]
    if len(matches) != 1:
        raise ValueError(f"No unique count for {published} with denominator {total}")
    return matches[0]


def feasible_tables(total, transition, control):
    smallest_overlap = max(0, transition + control - total)
    largest_overlap = min(transition, control)
    for both in range(smallest_overlap, largest_overlap + 1):
        transition_only = transition - both
        control_only = control - both
        neither = total - both - transition_only - control_only

        # Each control-only choice contributes a factor of 2 on the right.
        left, right = transition_only, 2 ** control_only
        decoded_right = right.bit_length() - 1
        if 2 ** decoded_right != right or left - decoded_right != transition - control:
            raise ArithmeticError("DNE decoding disagrees with the reported margins")
        yield {
            "switched_both": both,
            "transition_only": transition_only,
            "control_only": control_only,
            "stayed_both": neither,
            "dne_encoded": [left, right],
        }


def main():
    transition = recover_count(TRANSITION, PARTICIPANTS)
    control = recover_count(CONTROL, PARTICIPANTS)
    tables = list(feasible_tables(PARTICIPANTS, transition, control))
    bounds = {}
    for pattern in ("transition_only", "control_only"):
        counts = [row[pattern] for row in tables]
        bounds[pattern] = [min(counts), max(counts)]
    difference = Fraction(transition - control, PARTICIPANTS)
    result = {
        "source": SOURCE,
        "experiment": 2,
        "retained_participants": PARTICIPANTS,
        "published_switch_proportions": {"transition": TRANSITION, "control": CONTROL},
        "switch_counts": {"transition": transition, "control": control},
        "paired_rate_difference_exact": str(difference),
        "paired_rate_difference_percentage_points": float(100 * difference),
        "sample_count_bounds_from_margins": bounds,
        "feasible_tables_from_margins": tables,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

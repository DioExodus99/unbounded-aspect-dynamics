"""Recompute Phase 55 from Konkoly et al., Table 2 and Figures 2 and 3."""

import json
from collections import Counter
from fractions import Fraction
from itertools import product
from operator import add, sub


# Each row gives correct, incorrect, ambiguous and absent signals in that order.
TASKS = [
    ("USA", "math", (6, 1, 5, 19)),
    ("Germany", "math with Morse response", (0, 0, 0, 4)),
    ("Germany", "math with left-right response", (1, 2, 2, 45)),
    ("France", "tactile counting", (7, 2, 2, 2)),
    ("France", "sound discrimination", (0, 0, 2, 2)),
    ("France", "light discrimination", (0, 0, 0, 4)),
    ("France", "semantic discrimination", (12, 0, 14, 13)),
    ("France", "yes or no", (2, 0, 2, 1)),
    ("Netherlands", "math", (1, 0, 1, 6)),
]


def trial_summary(rows):
    correct, incorrect, ambiguous, absent = map(sum, zip(*(counts for _, _, counts in rows)))
    total = correct + incorrect + ambiguous + absent
    return {
        "trials": total,
        "correct": correct,
        "incorrect": incorrect,
        "ambiguous": ambiguous,
        "no_response": absent,
        "percent_correct_of_attempts": 100 * correct / total,
        "percent_correct_of_definite_answers": 100 * correct / (correct + incorrect),
    }


def expression_value(expression):
    left, op, right = expression
    return {"+": add, "-": sub}[op](left, right)


def score_example(delivered, online_answer, recalled):
    numerical_match = int(online_answer == expression_value(delivered))
    expression_match = int(delivered == recalled)
    return {
        "delivered": delivered,
        "in_sleep_answer": online_answer,
        "recalled_on_waking": recalled,
        "recalled_expression_value": expression_value(recalled),
        "numerical_match": numerical_match,
        "expression_match": expression_match,
        "dual_encoded": [numerical_match, 2 ** expression_match],
    }


def four_cue_model():
    # A uniform cue was correctly signaled before the hypothetical gap.
    # Each independent uniform guess is equally likely, including when unused.
    cues = range(1, 5)
    by_history = {name: Counter() for name in (
        "uninterrupted_with_memory", "resumed_with_memory", "resumed_without_information"
    )}
    for cue, guess in product(cues, repeat=2):
        by_history["uninterrupted_with_memory"][cue, cue, cue] += 1
        by_history["resumed_with_memory"][cue, cue, cue] += 1
        by_history["resumed_without_information"][cue, cue, guess] += 1

    # A tuple records the presented cue, the in-sleep report, and the waking report.
    support = sorted(set().union(*by_history.values()))
    outcomes = [
        {"observed": obs, "counts": {name: counts[obs] for name, counts in by_history.items()}}
        for obs in support
    ]
    wake_match = {
        name: str(Fraction(sum(n for (x, _, z), n in counts.items() if x == z),
                           counts.total()))
        for name, counts in by_history.items()
    }
    return {
        "equally_likely_draws_per_history": len(cues) ** 2,
        "joint_counts": outcomes,
        "waking_match_probability": wake_match,
        "memory_preserving_histories_have_identical_distributions":
            by_history["uninterrupted_with_memory"] == by_history["resumed_with_memory"],
    }


if __name__ == "__main__":
    output = {
        "source_doi": "10.1016/j.cub.2021.01.026",
        "lucid_rem_table_2": {
            "all_sites": trial_summary(TASKS),
            "excluding_single_french_participant": trial_summary(
                [row for row in TASKS if row[0] != "France"]
            ),
        },
        "illustrative_expressions": {
            "figure_2": score_example((8, "-", 6), 2, (8, "-", 6)),
            "figure_3": score_example((4, "-", 0), 4, (4, "+", 0)),
        },
        "hypothetical_four_cue_comparison": four_cue_model(),
    }
    print(json.dumps(output, indent=2))

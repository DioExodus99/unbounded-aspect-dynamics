"""Exact count and state-retention examples for a renewing cluster."""

import json
from fractions import Fraction


def count_history():
    size = 100
    history = []
    for phase, added, remade, degraded, released in (
        ("growth", 6, 8, 8, 1),
        ("peak plateau", 2, 10, 9, 3),
        ("decline", 2, 8, 11, 4),
    ):
        lost = degraded + released
        if remade > lost or lost > size:
            raise ValueError("Loss and replacement counts are incompatible")
        end = size + added + remade - lost
        history.append(dict(phase=phase, start=size, added=added, remade=remade,
                            degraded=degraded, released=released, end=end,
                            possible_release_counts_from_size_and_production=[0, lost]))
        size = end
    return history


def retention(replace, copy, steps, sites):
    original = (1 - replace) ** steps
    flip = replace * (1 - copy)
    agreement = (1 + (1 - 2 * flip) ** steps) / 2

    # Track original material, replacements matching the initial bit and
    # replacements differing from it as three disjoint states.
    old, same, different = Fraction(1), Fraction(0), Fraction(0)
    for _ in range(steps):
        old, same, different = (
            old * (1 - replace),
            old * replace * copy + same * (1 - flip) + different * flip,
            (old + same) * flip + different * (1 - flip),
        )
    if old != original or old + same != agreement or old + same + different != 1:
        raise ArithmeticError("Recurrence and closed form disagree")
    return {
        "copy_probability_given_replacement": float(copy),
        "original_material_survival": float(original),
        "site_agrees_with_initial_state": float(agreement),
        "all_sites_agree_independent": float(agreement ** sites),
        "dual_encoded_material_and_state": [float(original), 2 ** float(agreement)],
    }


if __name__ == "__main__":
    replace = Fraction(1, 5)
    steps, sites = 10, 20
    result = {
        "illustrative_count_history": count_history(),
        "maintained_sites": sites,
        "steps": steps,
        "replacement_probability_per_site_per_step": float(replace),
        "retention_models": [
            retention(replace, copy, steps, sites)
            for copy in (Fraction(1), Fraction(99, 100), Fraction(1, 2))
        ],
    }
    print(json.dumps(result, indent=2))

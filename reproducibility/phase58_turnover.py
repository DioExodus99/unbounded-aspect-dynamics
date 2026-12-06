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


def activity_profiles(history):
    """Treat each count interval as one hour of piecewise-constant material flow."""
    profiles = {}
    for name, multipliers in (("continuous", (1, 1)), ("pulsed", (2, 0))):
        phases = []
        for row in history:
            production = row["added"] + row["remade"]
            loss = row["degraded"] + row["released"]
            size = Fraction(row["start"])
            frames = []
            for multiplier in multipliers:
                produced_per_hour = multiplier * production
                lost_per_hour = multiplier * loss
                size += Fraction(produced_per_hour - lost_per_hour, 2)
                frames.append({"production_per_hour": produced_per_hour,
                               "loss_per_hour": lost_per_hour,
                               "end_size_in_continuous_flow_model": float(size)})
            if size != row["end"]:
                raise ArithmeticError("Activity profile changed the interval balance")
            phases.append({"phase": row["phase"], "half_hour_segments": frames,
                           "active_fraction": sum(f["production_per_hour"] + f["loss_per_hour"] > 0
                                                  for f in frames) / len(frames)})
        profiles[name] = phases
    return profiles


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
    history = count_history()
    result = {
        "illustrative_count_history": history,
        "illustrative_turnover_activity": activity_profiles(history),
        "maintained_sites": sites,
        "steps": steps,
        "replacement_probability_per_site_per_step": float(replace),
        "retention_models": [
            retention(replace, copy, steps, sites)
            for copy in (Fraction(1), Fraction(99, 100), Fraction(1, 2))
        ],
    }
    print(json.dumps(result, indent=2))

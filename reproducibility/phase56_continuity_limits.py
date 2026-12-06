"""Exact spacing bounds, random-probe limits, and a synthetic median filter check."""

import json
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import expm1, log
from statistics import median


def gap_bounds(times, max_pauses):
    """Sharp upper bounds given exact positive observations at these times."""
    if len(times) < 2 or max_pauses < 0:
        raise ValueError("Need endpoints and a nonnegative pause budget")
    widths = sorted((b - a for a, b in pairwise(times)), reverse=True)
    if min(widths) <= 0:
        raise ValueError("Observation times must strictly increase")
    return (widths[0] if max_pauses else 0, sum(widths[:max_pauses]))


def check_all_small_schedules(duration=7):
    """Enumerate possible missing unit intervals; a positive point splits a run."""
    schedules = 0
    for n_interior in range(duration):
        for interior in combinations(range(1, duration), n_interior):
            times = (0, *interior, duration)
            possible = []
            for absent in product((False, True), repeat=duration):
                runs = []
                for t, missing in enumerate(absent):
                    if missing:
                        if t in times or not absent[t - 1]:
                            runs.append(0)
                        runs[-1] += 1
                possible.append((len(runs), max(runs, default=0), sum(runs)))
            for k in range(len(times)):
                allowed = [r for r in possible if r[0] <= k]
                brute_bounds = (max(r[1] for r in allowed), max(r[2] for r in allowed))
                if brute_bounds != gap_bounds(times, k):
                    raise AssertionError((times, k, brute_bounds))
            schedules += 1
    return schedules


def random_probes(target):
    alpha = Fraction(1, 20)
    n = 1
    while (1 - target) ** n >= alpha:
        n += 1
    return {
        "target_fraction": str(target),
        "minimum_n_for_strict_upper_bound": n,
        "upper_fraction_after_all_positive": -expm1(log(float(alpha)) / n),
    }


def median_pulse(width):
    baseline = [1] * 50
    signal = baseline + [0] * width + baseline
    filtered = [median(signal[i:i + 25]) for i in range(len(signal) - 24)]
    return {"width_samples": width, "width_ms_at_250_hz": 4 * width,
            "zero_outputs": filtered.count(0)}


def main():
    examples = []
    for times in (list(range(11)), list(range(0, 11, 2)), [0, 1, 2, 6, 9, 10]):
        for k in (1, 2, len(times) - 1):
            largest, total = gap_bounds(times, k)
            duration = times[-1] - times[0]
            examples.append({
                "observation_times_s": times, "max_pauses": k,
                "longest_upper_s": largest, "total_upper_s": total,
                "dual_direct_fractions": [str(Fraction(t, duration)) for t in (largest, total)],
                "dual_encoded": [largest / duration, 2 ** (total / duration)],
            })
    # Published Supplementary Table 1 values are percentages on the pursuit ratio.
    circle = {"dreaming": "87.02", "waking_perception": "90.03", "waking_imagination": "64.76"}
    output = {
        "finite_examples": examples,
        "verified_schedules_on_seven_unit_intervals": check_all_small_schedules(),
        "ideal_random_probes": [random_probes(q) for q in (Fraction(1, 20), Fraction(1, 100))],
        "synthetic_25_point_median_on_binary_pulses": [median_pulse(w) for w in (12, 13)],
        "published_circle_pursuit_ratio_means_percent": circle,
        "dream_minus_waking_imagination_percentage_points":
            float(Fraction(circle["dreaming"]) - Fraction(circle["waking_imagination"])),
        "study_doi": "10.1038/s41467-018-05547-0",
        "supplement_sha256": "332c255e26bcafb496c2fe04e1a0e16a328fbbf038a76c99204051834033799b",
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()

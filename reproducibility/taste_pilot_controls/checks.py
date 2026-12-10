"""Reproduce the five design checks using only Python's standard library."""
import argparse
import itertools
import json
import math
from pathlib import Path
from statistics import correlation, mean


def timing_pair(amplitude):
    base = 1.0
    high, low = base + amplitude, base - amplitude
    return [base, high, base, base, low, base], [base, low, base, base, high, base]


def matched_peak(amplitude):
    early, late = timing_pair(amplitude)
    assert sorted(early) == sorted(late) and early == list(reversed(late))
    variation = sum(abs(y - x) for x, y in zip(early, early[1:]))
    gap = mean(early[:3]) - mean(late[:3])
    assert math.isclose(gap, 2 * amplitude / 3)
    return dict(amplitude=amplitude, total=sum(early), peak=max(early),
                floor=min(early), variation=variation, early_mean_gap=gap)


def filtered_area(levels, duration, tau=0.5):
    """Exact integral through duration of an input passed through a first-order sensor."""
    state = 1.0
    area = 0.0
    for level in levels:
        if duration <= 0:
            break
        span = min(1.0, duration)
        decay = math.exp(-span / tau)
        area += level * span + (state - level) * tau * (1.0 - decay)
        state = level + (state - level) * decay
        duration -= span
    return area


def clock_offset(delay):
    early, late = timing_pair(0.3)
    correct = (filtered_area(early, 3) - filtered_area(late, 3)) / 3
    measured = (filtered_area(early, 3 - delay) - filtered_area(late, 3 - delay)) / 3
    # Independent quadrature of the first positive rectangular pulse's response.
    t = [(k + 0.5) * 3 / 15000 - delay for k in range(15000)]
    def rise(age):
        return 1 - math.exp(-age / 0.5) if age > 0 else 0.0
    simulated = mean(0.6 * (rise(x-1) - rise(x-2)) for x in t)
    assert abs(simulated - measured) < 1e-8
    return dict(delay_bins=delay, aligned_gap=correct, command_aligned_gap=measured,
                fraction_recovered=measured / correct)


def later_taste(weight):
    prefix = [1.0, 1.3, 0.7]
    high_end = prefix + [0.7, 1.0, 1.3]
    low_end = prefix + [1.3, 1.0, 0.7]
    assert high_end[:3] == low_end[:3] and sorted(high_end) == sorted(low_end)
    def judgment(levels):
        return (1.0 - weight) * mean(levels[:3]) + weight * levels[-1]
    a = mean(high_end[:3]) - mean(low_end[:3])
    b = judgment(high_end) - judgment(low_end)
    assert math.isclose(b, 0.6 * weight, abs_tol=1e-14)
    denominator = 1 + a*a + b*b
    x, y, z = 2*a/denominator, 2*b/denominator, (denominator-2)/denominator
    assert math.isclose(a, x/(1-z), abs_tol=1e-14)
    assert math.isclose(b, y/(1-z), abs_tol=1e-14)
    return dict(last_bin_weight=weight, physical_prefix_gap=a, modeled_rating_gap=b,
                direct_DNE=[x, y, z])


def shared_signal(gain):
    # All eight sign combinations have equal probability. The three inputs are independent.
    outcomes = list(itertools.product((-1, 1), repeat=3))
    left = [x + gain * common for x, _, common in outcomes]
    right = [y + gain * common for _, y, common in outcomes]
    observed = correlation(left, right)
    assert math.isclose(observed, gain**2 / (1 + gain**2), abs_tol=1e-14)
    return dict(common_to_local_amplitude=gain, independent_component_r=0.0, observed_r=observed)


def missing_choices(missing):
    assigned = 400
    observed = assigned - missing
    assert observed * 55 % 100 == 0
    early = observed * 55 // 100
    possible = [(early + missing_early) / assigned for missing_early in range(missing + 1)]
    return dict(assigned=assigned, missing=missing, observed_choices=observed, observed_early=early,
                observed_fraction=early/observed, lower=min(possible), upper=max(possible))


def checks():
    return {
        "46193": [matched_peak(a) for a in (0.1, 0.2, 0.3, 0.4)],
        "46194": [clock_offset(d) for d in (0.0, 0.5, 1.0, 2.0)],
        "46195": [later_taste(w) for w in (0.0, 0.1, 0.25, 0.5)],
        "46196": [shared_signal(g) for g in (0.0, 0.5, 1.0, 2.0)],
        "46197": [missing_choices(n) for n in (0, 20, 40, 80)],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(checks(), indent=2, allow_nan=False) + "\n")

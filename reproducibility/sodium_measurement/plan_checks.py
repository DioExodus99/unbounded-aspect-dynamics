"""Replay sodium shell crossings and calculate prospective paired-design precision."""

import csv
from pathlib import Path
import sys

import numpy as np
from scipy.stats import nct, t

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reproducibility/matched_water"))
from design import SEEDS
from extract_cases import image, trajectory

OUT = ROOT / "results/sodium_measurement"
OUTER_RADII_NM = (0.32, 0.34, 0.36)
MINIMUM_SPANS_PS = (0, 1, 2)
FRAME_PS = 0.25


def save(name, rows):
    with (OUT / name).open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=rows[0], delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def any_stretch(outside, span_ps):
    """Require the first and last sampled outside positions to span the given time."""
    frames = 1 + round(span_ps / FRAME_PS)
    windows = np.lib.stride_tricks.sliding_window_view(outside, frames, axis=0)
    return windows.all(axis=-1).any(axis=0)


def crossing_counts(seed):
    coordinates, atoms = trajectory(seed)
    original = retained = coarse = 0
    tallies = np.zeros((len(OUTER_RADII_NM), len(MINIMUM_SPANS_PS)), dtype=int)
    for ion in atoms["Na"]:
        relative = coordinates - coordinates[:, ion, None]
        r_water = np.linalg.norm(image(relative[:, atoms["O"]]), axis=-1)
        r_chloride = np.linalg.norm(image(relative[:, atoms["Cl"]]), axis=-1).min(axis=1)
        for start in range(0, 201, 4):
            if r_chloride[start] <= 0.348:
                continue
            stop = start + 200
            inside = r_water[start] <= 0.32
            at_both = inside & (r_water[stop] <= 0.32)
            original += int(inside.sum())
            retained += int(at_both.sum())
            interior = r_water[start + 1:stop, at_both]
            coarse_grid = r_water[start + 40:stop:40, at_both]
            coarse += int((coarse_grid > 0.32).any(axis=0).sum())
            for i, radius in enumerate(OUTER_RADII_NM):
                outside = interior > radius
                for j, span in enumerate(MINIMUM_SPANS_PS):
                    tallies[i, j] += int(any_stretch(outside, span).sum())
    return original, retained, coarse, tallies


def count_crossings():
    rows = []
    with (ROOT / "results/matched_water/cadence_50ps.tsv").open() as handle:
        published = {row["seed"]: row for row in csv.DictReader(handle, delimiter="\t")}
    for seed in SEEDS:
        original, retained, coarse, tallies = crossing_counts(seed)
        reference = published[str(seed)]
        keys = ("original_cases", "present_at_50ps", "coarse_returns", "fine_returns")
        assert (original, retained, coarse, tallies[0, 0]) == tuple(int(reference[k]) for k in keys)
        assert np.all(np.diff(tallies, axis=0) <= 0) and np.all(np.diff(tallies, axis=1) <= 0)
        for i, radius in enumerate(OUTER_RADII_NM):
            for j, span in enumerate(MINIMUM_SPANS_PS):
                count = int(tallies[i, j])
                rows.append(dict(seed=seed, outer_nm=radius, minimum_sampled_span_ps=span,
                                 original_cases=original, present_at_both=retained,
                                 detected=count, fraction=count / retained))
    pooled = []
    for radius in OUTER_RADII_NM:
        for span in MINIMUM_SPANS_PS:
            selected = [r for r in rows if r["outer_nm"] == radius and r["minimum_sampled_span_ps"] == span]
            sums = {k: sum(r[k] for r in selected) for k in ("original_cases", "present_at_both", "detected")}
            pooled.append(dict(seed="pooled", outer_nm=radius, minimum_sampled_span_ps=span,
                               **sums, fraction=sums["detected"] / sums["present_at_both"]))
    save("return_definition.tsv", rows + pooled)
    return rows


def sphere_comparison(rows):
    """Equal weight per training run for both estimators, conditional on both endpoints."""
    strict = [r for r in rows if r["outer_nm"] == 0.36 and r["minimum_sampled_span_ps"] == 2]
    scores = []
    for test in strict:
        train = np.array([r["fraction"] for r in strict if r["seed"] != test["seed"]])
        ordinary = train.mean()
        vector = np.array([np.sqrt(train).mean(), np.sqrt(1 - train).mean()])
        sphere = vector[0] ** 2 / np.dot(vector, vector)
        fraction = test["fraction"]
        def brier(p):
            return fraction * (1 - p) ** 2 + (1 - fraction) * p ** 2
        scores.append(dict(held_out_seed=test["seed"], cases=test["present_at_both"],
                           observed_fraction=fraction, ordinary_probability=ordinary,
                           sphere_probability=sphere, ordinary_brier=brier(ordinary),
                           sphere_brier=brier(sphere)))
    save("sphere_comparison.tsv", scores)


def precision():
    # Each residual is an illustrative net bound for the complete four-cell contrast.
    residuals = {"temperature": 0.10 * 0.80, "molality": 0.005 * 4.0,
                 "calibration": 0.15, "baseline": 0.10}
    bias = sum(residuals.values())
    rows = []
    for sd in (0.75, 1.5, 3.0):
        for n in (6, 12, 16, 20, 24, 32):
            critical = t.ppf(0.975, n - 1)
            half = critical * sd / np.sqrt(n)
            noncentrality = np.sqrt(n) / sd  # Hypothesized true difference of 1 cm^-1.
            power = nct.sf(critical, n - 1, noncentrality) + nct.cdf(-critical, n - 1, noncentrality)
            rows.append(dict(independent_blocks=n, assumed_contrast_sd_cm_1=sd,
                             random_95_half_width=float(half), residual_bias_bound_cm_1=bias,
                             guarded_half_width=float(half + bias),
                             two_sided_power_true_1cm_1_zero_bias=float(power)))
    save("precision.tsv", rows)
    coordination_margin = t.ppf(0.95, 11) * 0.35 / np.sqrt(12) + 0.07
    print(f"Illustrative guarded 90% coordination half-width: {coordination_margin:.4f} waters/Na")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sphere_comparison(count_crossings())
    precision()

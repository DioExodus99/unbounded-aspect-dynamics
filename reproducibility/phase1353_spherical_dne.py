"""Compare one constrained spherical rotation with a one-parameter planar shift."""

import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "results/after_display/word_by_observer.tsv"
OUTPUT = ROOT / "results/phase1353_spherical_dne"
SCALES = (1.0, 0.5, 2.0)


def lift(readings, scale):
    """Use equal declared scales on both direct DNE coordinates."""
    u, v = (np.asarray(readings) / scale).T
    r2 = u * u + v * v
    return np.column_stack((2 * u, 2 * v, r2 - 1)) / (1 + r2)[:, None]


def decode(points, scale):
    return scale * points[:, :2] / (1 - points[:, 2, None])


def rotate(points, angle):
    # This sign moves the south pole toward +X for a positive angle.
    x, y, z = points.T
    c, s = np.cos(angle), np.sin(angle)
    return np.column_stack((c * x - s * z, y, s * x + c * z))


def predict(model, readings, coefficient, scale):
    if model == "sphere":
        return decode(rotate(lift(readings, scale), coefficient), scale)
    if model == "flat":
        return readings + [coefficient, 0.0]
    raise ValueError(f"Unknown model {model}")


def fit(model, baseline, target, scale):
    def loss(coefficient):
        forecast = np.clip(predict(model, baseline, coefficient, scale), 0, 1)
        return np.mean((forecast - target) ** 2)

    bound = np.pi / 2 if model == "sphere" else 1.0
    grid = np.linspace(-bound, bound, 129)
    losses = [loss(k) for k in grid]
    best = int(np.argmin(losses))
    lo, hi = grid[max(best - 1, 0)], grid[min(best + 1, len(grid) - 1)]
    refined = minimize_scalar(loss, bounds=(lo, hi), method="bounded",
                              options={"xatol": 1e-12})
    return min((grid[best], refined.x), key=loss)


def evaluate(baseline, target, observers, scale):
    forecasts = {"unchanged": baseline.copy()}
    summary = {}
    coefficients = {}
    clipped = {}
    for model in ("flat", "sphere"):
        raw = np.empty_like(target)
        fits = []
        for i in range(len(target)):
            train = np.arange(len(target)) != i
            k = fit(model, baseline[train], target[train], scale)
            raw[i] = predict(model, baseline[i:i + 1], k, scale)[0]
            fits.append(k)
        coefficients[model] = fits
        clipped[model] = int(np.count_nonzero((raw < 0) | (raw > 1)))
        forecasts[model] = np.clip(raw, 0, 1)

    for name, values in forecasts.items():
        errors = values - target
        summary[name] = {
            "pooled_rmse_pp": float(100 * np.sqrt(np.mean(errors ** 2))),
            "feature_rmse_pp": (100 * np.sqrt(np.mean(errors ** 2, axis=0))).tolist(),
            "mean_predicted_change_pp": (100 * np.mean(values - baseline, axis=0)).tolist(),
        }
    def per_person_mse(model):
        return np.mean((forecasts[model] - target) ** 2, axis=1)

    rows = []
    for i, observer in enumerate(observers):
        row = {"observer": observer, "scale": scale}
        for name, values in {"unrelated": baseline, "related": target, **forecasts}.items():
            row[name + "_word"], row[name + "_case"] = values[i]
        row["flat_shift"], row["sphere_radians"] = coefficients["flat"][i], coefficients["sphere"][i]
        rows.append(row)
    start_y = lift(baseline, scale)[:, 1]
    end_y = lift(target, scale)[:, 1]
    # With +Y as polar axis, the closest point on the starting circle has the
    # endpoint's longitude. Their meridional separation is the latitude gap.
    latitude_gap = np.degrees(np.abs(np.arcsin(end_y) - np.arcsin(start_y)))
    for i, row in enumerate(rows):
        row["start_sphere_y"] = start_y[i]
        row["end_sphere_y"] = end_y[i]
        row["off_circle_degrees"] = latitude_gap[i]
    return {
        "scale": scale, "models": summary, "coordinates_clipped": clipped,
        "median_off_circle_degrees": float(np.median(latitude_gap)),
        "mean_change_sphere_y": float(np.mean(end_y - start_y)),
        "people_with_decreased_sphere_y": int(np.sum(end_y < start_y)),
        "people_sphere_beats_flat": int(np.sum(per_person_mse("sphere") < per_person_mse("flat"))),
    }, rows


def main():
    with INPUT.open() as source:
        people = [r for r in csv.DictReader(source, delimiter="\t") if r["experiment"] == "3"]
    observers = [int(r["observer"]) for r in people]
    assert len(set(observers)) == len(people) == 18

    def paired(condition):
        return np.array([[float(r["exact_" + condition]), float(r["feat_acc_" + condition])]
                         for r in people])

    baseline, target = paired("unrelated"), paired("related")
    all_readings = np.vstack((baseline, target))
    signed = np.vstack((all_readings, -all_readings, [[0.0, 0.0], [2.0, -1.0]]))
    summaries, rows = [], []
    for scale in SCALES:
        points = lift(signed, scale)
        assert np.allclose(np.linalg.norm(points, axis=1), 1)
        assert np.allclose(decode(points, scale), signed)
        assert np.allclose(points[:, :2], (1 - points[:, 2, None]) * signed / scale)
        assert np.all(points[:, 2] < 1)
        rotated = rotate(points, 0.2)
        assert np.allclose(rotated[:, 1], points[:, 1])
        assert np.allclose(rotate(rotated, -0.2), points)
        assert np.allclose(np.linalg.norm(rotated, axis=1), 1)
        summary, folds = evaluate(baseline, target, observers, scale)
        summaries.append(summary)
        rows.extend(folds)
    start, end = lift(np.vstack((baseline.mean(axis=0), target.mean(axis=0))), 1.0)
    group_distance = np.arctan2(np.linalg.norm(np.cross(start, end)), start @ end)
    report = {
        "input": str(INPUT.relative_to(ROOT)), "experiment": 3, "n": len(people),
        "columns": ["exact_word", "letter_case"],
        "group_means_angle_degrees_unit_scale": float(np.degrees(group_distance)),
        "unrelated_mean": baseline.mean(axis=0).tolist(), "related_mean": target.mean(axis=0).tolist(),
        "observed_mean_change_pp": (100 * (target - baseline).mean(axis=0)).tolist(),
        "comparisons": summaries,
    }
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "summary.json").write_text(json.dumps(report, indent=2) + "\n")
    with (OUTPUT / "predictions.tsv").open("w", newline="") as dest:
        writer = csv.DictWriter(dest, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return report


if __name__ == "__main__":
    main()

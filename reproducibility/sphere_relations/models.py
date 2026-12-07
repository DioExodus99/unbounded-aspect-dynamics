"""Fit geometry in the original two rate coordinates and score transfers."""

import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from phase1353_spherical_dne import lift, decode

NAMES = ("unchanged", "mean", "translation", "shrinkage", "plane", "sphere")


def rigid_matrix(source, target):
    left, _, right = np.linalg.svd(target.T @ source)
    left[:, -1] *= np.linalg.det(left @ right)
    return left @ right


def spherical_predictions(pairs, rotation, scale):
    points = lift(pairs, scale) @ rotation.T
    denom = np.maximum(1 - points[:, 2, None], np.finfo(float).eps)
    return scale * points[:, :2] / denom


def fit(source, target, scale):
    start, end = source.mean(axis=0), target.mean(axis=0)
    a, b = source - start, target - end
    plane = rigid_matrix(a, b)
    spread = np.sum(a * a)
    shrinkage = max(0.0, np.sum(a * b) / spread) if spread else 0.0
    lifted = lift(source, scale)
    chord_fit = rigid_matrix(lifted, lift(target, scale))

    def residual(rotvec):
        matrix = Rotation.from_rotvec(rotvec).as_matrix()
        return (spherical_predictions(source, matrix, scale) - target).ravel()

    starts = (np.zeros(3), Rotation.from_matrix(chord_fit).as_rotvec(),
              np.array([0.6, -0.4, 0.5]), np.array([-0.6, 0.4, -0.5]))
    fits = [least_squares(residual, init, ftol=1e-13, gtol=1e-13, xtol=1e-13,
                          max_nfev=1200) for init in starts]
    good = [f for f in fits if f.success and np.isfinite(f.cost)]
    if not good:
        raise RuntimeError("No spherical fit converged")
    best = min(good, key=lambda f: f.cost)
    sphere = Rotation.from_rotvec(best.x).as_matrix()
    return dict(start=start, end=end, shrinkage=shrinkage, plane=plane, sphere=sphere, scale=scale,
                converged_starts=len(good), best_training_sse=2 * best.cost)


def predict(pairs, model):
    a = pairs - model["start"]
    return dict(unchanged=pairs.copy(), mean=np.broadcast_to(model["end"], pairs.shape),
                translation=a + model["end"], shrinkage=model["shrinkage"] * a + model["end"],
                plane=a @ model["plane"].T + model["end"],
                sphere=spherical_predictions(pairs, model["sphere"], model["scale"]))


def separation(pairs):
    points = lift(pairs, 1.0)
    i, j = np.triu_indices(len(points), 1)
    left, right = points[i], points[j]
    return np.degrees(np.arctan2(np.linalg.norm(np.cross(left, right), axis=1),
                                 np.sum(left * right, axis=1)))


def controls():
    # Grid points are interior probabilities. Predictions can also be tested before clipping.
    grid = np.array([(a, b) for a in (0.12, 0.28, 0.48, 0.68) for b in (0.20, 0.40, 0.60, 0.75)])
    shift = np.array([0.14, 0.0])
    shifted = lift(grid + shift, 1.0)
    def circle_residual(points, b):
        return points[:, 1] + b * points[:, 2] - b

    def magnitude(x):
        return float(np.max(np.abs(x)))

    # Independent expression of the transported shift directly in X,Y,Z.
    x, y, z = lift(grid, 1.0).T
    d = shift[0]
    h = 2 + 2 * d * x + d * d * (1 - z)
    transported = np.column_stack((2 * (x + d * (1 - z)) / h, 2 * y / h,
                                   1 - 2 * (1 - z) / h))
    held = np.array([[0.18, 0.33], [0.39, 0.68], [0.51, 0.24], [0.61, 0.49]])
    angle = 0.23
    plane = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    def planar(p):
        return (p - [0.4, 0.5]) @ plane.T + [0.43, 0.54]
    rigid = Rotation.from_rotvec([0.12, -0.19, 0.09]).as_matrix()
    def spherical(p):
        return spherical_predictions(p, rigid, 1.0)

    experiments = {}
    for name, truth in (("plane", planar), ("sphere", spherical)):
        out = predict(held, fit(grid, truth(grid), 1.0))
        experiments[name] = {k: 100 * np.sqrt(np.mean((out[k] - truth(held)) ** 2)) for k in ("plane", "sphere")}
        assert experiments[name][name] < 1e-7
    result = dict(grid_points=len(grid), heldout_points=len(held),
                  circle_residual=magnitude(circle_residual(shifted, grid[:, 1])),
                  max_fixed_y_change=magnitude(y - shifted[:, 1]),
                  transport_residual=magnitude(transported - shifted),
                  inverse_residual=magnitude(decode(transported, 1.0) - grid - shift),
                  known_rule_test_rmse_pp=experiments)
    assert max(result[k] for k in ("circle_residual", "transport_residual", "inverse_residual")) < 1e-12
    assert result["max_fixed_y_change"] > 0.01
    return result

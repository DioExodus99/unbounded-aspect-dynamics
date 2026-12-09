"""Finite-cohort first-passage benchmarks. All times are in nanoseconds."""
import numpy as np
from scipy.linalg import expm

RATE_SETS = {"Eigen-Tamm": (.8, 1., .5, .0001, .0008),
             "Atkinson-Petrucci": (.56, .072, .037, .00014, .0008)}
CLOCKS = ("S_exit", "D_exit", "C_exit", "S_to_F", "D_to_F")
SPACING = (.2, 1., 5., 20., 100.)
GRID = np.geomspace(.001, 1_000_000, 3601)
STATES = "DSC"


def distribution(rates, clock, times):
    df, ds, sd, sc, cs = rates
    q = np.array([[-df-ds, ds, 0.], [sd, -sd-sc, sc], [0., cs, -cs]])
    start = STATES.index(clock[0])
    if clock.endswith("exit"):
        mean = -1 / q[start, start]
        return mean, np.exp(-times / mean)
    means = np.linalg.solve(-q, np.ones(3))
    survival = np.array([expm(t*q)[start].sum() for t in times])
    return means[start], survival


def fit(observed, curves):
    index = np.argmin(np.sum((curves - observed)**2, axis=1))
    return float(GRID[index]) if 0 < index < len(GRID)-1 else None


def simulate():
    rows = []
    for source, rates in RATE_SETS.items():
        for clock in CLOCKS:
            for spacing in SPACING:
                times = spacing * np.array([1, 2, 4, 8, 16, 32])
                truth, survival = distribution(rates, clock, times)
                bins = -np.diff(np.r_[1., survival, 0.])
                assert np.all(bins >= -1e-13) and abs(bins.sum()-1) < 1e-12
                bins = np.maximum(0., bins)
                curves = np.exp(-times / GRID[:, None])
                angles = np.arcsin(np.sqrt(curves))
                for rep in range(1, 11):
                    phase = 16159 + len(rows)
                    rng = np.random.default_rng(phase)
                    counts = 256 - np.cumsum(rng.multinomial(256, bins/bins.sum())[:-1])
                    obs = counts / 256
                    ordinary = sphere = None
                    if obs[0] > 0 and obs[-1] < 1:
                        ordinary = fit(obs, curves)
                        sphere = fit(np.arcsin(np.sqrt(obs)), angles)
                    row = dict(phase=phase, source=source, clock=clock, spacing_ns=spacing, replicate=rep,
                               model_mean_ns=truth, survivors=",".join(map(str,counts)))
                    for name, value in (("ordinary", ordinary), ("sphere", sphere)):
                        row[name+"_ns"] = value
                        row[name+"_fold_error"] = None if value is None else max(value/truth,truth/value)
                        row[name+"_success"] = int(value is not None and .5 <= value/truth <= 2.)
                    rows.append(row)
    return rows

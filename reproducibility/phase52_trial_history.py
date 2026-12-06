"""Estimate behavioral carryover in Experiment 1 of OSF 8kmuv, change blocks."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.io import loadmat

from phase51_action_revision import SOURCE_SHA256


def subject_result(data):
    # Sort by block then trial. Retain the full sequence while constructing lags.
    rows = data[np.lexsort((data[:, 0], data[:, 1]))]
    if rows.shape != (540, 12) or not np.array_equal(rows[:, 0], np.tile(np.arange(1, 91), 6)):
        raise ValueError("Unexpected trial sequence")
    if not np.array_equal(rows[:, 1], np.repeat(np.arange(1, 7), 90)):
        raise ValueError("Incomplete block")
    change = rows[:, 3]
    if not np.isin(change, [0, 1]).all():
        raise ValueError("Unexpected change indicator")
    ix = np.flatnonzero((rows[:, 0] >= 7) & (rows[:, 0] <= 89) & (change == 0))
    current = rows[ix]
    if not np.isin(current[:, 8], [1, 2, 99]).all():
        raise ValueError("Unexpected GO outcome")
    history = change[ix[:, None] - np.arange(1, 4)]
    block = current[:, 1, None] == np.arange(2, 7)
    levels = np.unique(current[:, 11])
    pulse = current[:, 11, None] == levels[1:]
    x = np.column_stack((history, np.ones(len(ix)), block, (current[:, 0] - 48) / 40, pulse))
    correct = current[:, 8] == 1
    rt = current[:, 7]
    eligible = correct & (rt >= 150) & (rt <= 1000)
    first = history[eligible, 0].astype(bool)
    rt_selected = rt[eligible]
    result = {}
    for key, design, outcome in [
        ("rt_ms", x[eligible], rt_selected),
        ("accuracy_pp", x, 100 * correct.astype(float)),
    ]:
        coef, _, rank, _ = np.linalg.lstsq(design, outcome, rcond=None)
        if rank != design.shape[1]:
            raise ValueError("Rank-deficient participant model")
        result[key] = coef[:3].tolist()
    return {
        **result, "accuracy_trials": len(ix), "rt_trials": int(eligible.sum()),
        "rt_after_change": int(first.sum()), "rt_after_go": int((~first).sum()),
        "unadjusted_lag1_ms": float(rt_selected[first].mean() - rt_selected[~first].mean()),
    }


def analyze(path):
    with path.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SOURCE_SHA256:
            raise ValueError("OSF source checksum differs from Phase 51")
    records = []
    with ZipFile(path) as zf:
        for sid in range(1, 25):
            trial_file = io.BytesIO(zf.read(f"SCM1_Task/data/Subject{sid}.mat"))
            data = loadmat(trial_file, simplify_cells=True, variable_names=["BHV_SCM1"])
            records.append(subject_result(data["BHV_SCM1"]["DataChange"]))
    draws = np.random.default_rng(52).integers(24, size=(10000, 24))
    summary = {}
    for key in ("rt_ms", "accuracy_pp", "unadjusted_lag1_ms"):
        values = np.array([r[key] for r in records])
        bootstrap = values[draws].mean(axis=1)
        summary[key] = {
            "mean": values.mean(axis=0).tolist(),
            "lower_95": np.quantile(bootstrap, .025, axis=0).tolist(),
            "upper_95": np.quantile(bootstrap, .975, axis=0).tolist(),
            "participants_positive": (values > 0).sum(axis=0).tolist(),
        }
    return {
        "source_sha256": SOURCE_SHA256, "participants": len(records),
        "totals": {k: sum(r[k] for r in records) for k in (
            "accuracy_trials", "rt_trials", "rt_after_change", "rt_after_go")},
        "estimates": summary, "participant_results_in_source_order": records,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive", type=Path)
    print(json.dumps(analyze(ap.parse_args().archive), indent=2, allow_nan=False))

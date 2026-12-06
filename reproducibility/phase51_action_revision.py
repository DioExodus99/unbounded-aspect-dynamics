"""Analyze Experiment 1 change blocks from the original OSF SCM1_Task.zip."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.io import loadmat


SOURCE_SHA256 = "01e3686183e66faf64f3f5a9d609a448d3d60832ede3fef0ab809a45451e58f8"


def participant(data):
    if data.shape != (540, 12) or not np.all(np.isin(data[:, 3], [0, 1])):
        raise ValueError("Unexpected trial layout")
    if not np.all(np.isin(data[:, 2], [1, 2])) or not np.all(np.isin(data[:, 6], [0, 1, 2, 3])):
        raise ValueError("Unexpected cue or pedal encoding")
    change = data[data[:, 3] == 1]
    go = data[data[:, 3] == 0]
    if len(change) != 180 or len(set(map(tuple, data[:, :2]))) != 540:
        raise ValueError("Unexpected trial count or repeated block/trial identifier")
    initial, key, code = change[:, 2], change[:, 6], change[:, 8]
    replacement = key == (3 - initial)
    original = key == initial
    both = key == 3
    neither = key == 0
    if not np.array_equal(code, np.where(neither, 999, np.where(replacement, 3, 4))):
        raise ValueError("Response key and change outcome code disagree")
    rt = change[:, 10]
    good_rt = replacement & np.isfinite(rt) & (rt >= 150) & (rt <= 1000)
    go_correct = go[:, 8] == 1
    good_go_rt = go_correct & np.isfinite(go[:, 7]) & (go[:, 7] >= 150) & (go[:, 7] <= 1000)
    if not good_rt.any() or not good_go_rt.any():
        raise ValueError("Participant has no eligible latency")
    counts = {
        "change_trials": len(change), "replacement_only": int(replacement.sum()),
        "original_only": int(original.sum()), "both_pedals": int(both.sum()),
        "no_pedal": int(neither.sum()), "change_in_latency_window": int(good_rt.sum()),
        "replacement_nonpositive_signal_rt": int(np.sum(replacement & (rt <= 0))),
        "go_trials": len(go), "go_coded_correct": int(go_correct.sum()),
        "go_in_latency_window": int(good_go_rt.sum()),
    }
    fractions = {k + "_fraction": counts[k] / len(change)
                 for k in ("replacement_only", "original_only", "both_pedals", "no_pedal", "change_in_latency_window")}
    return counts, {
        **fractions, "go_accuracy": float(go_correct.mean()),
        "change_median_ms": float(np.median(rt[good_rt])),
        "go_median_ms": float(np.median(go[good_go_rt, 7])),
    }


def analyze(path):
    with path.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SOURCE_SHA256:
            raise ValueError("Source differs from the analyzed OSF archive")
    totals, records = {}, []
    with ZipFile(path) as archive:
        for sid in range(1, 25):
            source = io.BytesIO(archive.read(f"SCM1_Task/data/Subject{sid}.mat"))
            data = loadmat(source, variable_names=["BHV_SCM1"], simplify_cells=True)["BHV_SCM1"]["DataChange"]
            counts, metrics = participant(data)
            for key, value in counts.items():
                totals[key] = totals.get(key, 0) + value
            records.append(metrics)
    draws = np.random.default_rng(51).integers(len(records), size=(10000, len(records)))
    summary = {}
    for key in records[0]:
        values = np.array([row[key] for row in records])
        summary[key] = {
            "participant_mean": float(values.mean()),
            "descriptive_95pct_interval": np.quantile(values[draws].mean(axis=1), [0.025, 0.975]).tolist(),
        }
    return {"source": "https://osf.io/4an3y/", "sha256": SOURCE_SHA256,
            "participants": len(records), "trial_counts": totals, "across_participants": summary}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    print(json.dumps(analyze(parser.parse_args().archive), indent=2, allow_nan=False))

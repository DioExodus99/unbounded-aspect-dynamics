"""Reproduce the Phase 61 scalp response-order pilot from OpenNeuro ds005620 v1.0.0."""

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression

SENSOR_GROUPS = {
    "front_left": ["F1", "F3", "F5", "FC3"],
    "front_right": ["F2", "F4", "F6", "FC4"],
    "central_left": ["C1", "C3", "C5", "CP3"],
    "central_right": ["C2", "C4", "C6", "CP4"],
    "back_left": ["P1", "P3", "P5", "PO3"],
    "back_right": ["P2", "P4", "P6", "PO4"],
}
GROUP_PAIRS = list(combinations(range(len(SENSOR_GROUPS)), 2))
ROOT = Path(__file__).resolve().parents[1]


def table(path):
    with path.open(encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def load_run_epochs(bids, row, cache):
    person, run = row["participant"], row["run"]
    prefix = f"{person}_task-sed_acq-tms_run-{run}"
    directory = bids / person / "eeg"
    header = directory / (prefix + "_eeg.vhdr")
    data_path = directory / (prefix + "_eeg.eeg")
    raw_header = ((cache / (prefix + ".vhdr")) if cache else header).read_bytes()
    header_text = raw_header.decode("utf-8-sig")
    for setting in ["SamplingInterval=200.0", "DataOrientation=MULTIPLEXED", "BinaryFormat=IEEE_FLOAT_32"]:
        if setting not in header_text:
            raise ValueError(f"{prefix}: unsupported BrainVision format ({setting})")
    channels = table(directory / (prefix + "_channels.tsv"))
    names = [channel["name"] for channel in channels]
    header_info = re.findall(r"^Ch\d+=([^,]+),[^,]*,([^,]+),([^\r\n]+)", header_text, re.M)
    if [channel[0] for channel in header_info] != names or any(x[2] != "µV" for x in header_info):
        raise ValueError(f"{prefix}: inconsistent channels or units")
    gains = np.array([float(channel[1]) for channel in header_info])
    scalp = [i for i, ch in enumerate(channels) if ch["type"] == "EEG"
             and ch["status"] == "good" and "EOG" not in ch["name"].upper()]
    groups = [[names.index(name) for name in group] for group in SENSOR_GROUPS.values()]
    if not set(sum(groups, [])) <= set(scalp):
        raise ValueError(f"{prefix}: missing an eligible analysis sensor")

    sample_bytes = len(names) * 4
    if data_path.is_symlink():
        size = int(re.search(r"SHA256E-s(\d+)--", data_path.readlink().name)[1])
    else:
        size = data_path.stat().st_size
    sample_count = size // sample_bytes
    events = table(directory / (prefix + "_events.tsv"))
    pulses = [int(e["sample"]) for e in events if e["trial_type"] == "Response/R128"
              and 1200 <= int(e["sample"]) <= sample_count - 1300][-32:]
    if len(pulses) != 32 or pulses != sorted(set(pulses)):
        raise ValueError(f"{prefix}: inadequate or unordered pulse markers")
    digest = hashlib.sha256()
    epochs = []
    for pulse in pulses:
        if cache:
            block = (cache / f"{prefix}_{pulse}.bin").read_bytes()
        else:
            with data_path.open("rb") as stream:
                stream.seek((pulse - 1200) * sample_bytes)
                block = stream.read(2500 * sample_bytes)
        digest.update(block)
        signal = np.frombuffer(block, dtype="<f4").reshape(2500, len(names))
        # 20-ms bins. The pulse and its immediate aftermath do not enter the calculation.
        binned = signal.reshape(25, 100, len(names)).mean(axis=1, dtype=float) * gains
        binned -= np.median(binned[:, scalp], axis=1, keepdims=True)
        grouped = np.stack([np.median(binned[:, g], axis=1) for g in groups], axis=1)
        response = grouped[15:25] - np.median(grouped[:10], axis=0)
        if not np.isfinite(response).all():
            raise ValueError(f"{prefix}: nonfinite signal")
        epochs.append(response)
    return np.array(epochs), digest.hexdigest()


def summarize_run(bids, row, cache):
    epochs, checksum = load_run_epochs(bids, row, cache)
    # At least 23/32 consistent signs in two consecutive bins of the same polarity.
    positive = (epochs > 0).sum(axis=0) >= 23
    negative = (epochs < 0).sum(axis=0) >= 23
    sustained = (positive[:-1] & positive[1:]) | (negative[:-1] & negative[1:])
    onsets = [int(60 + 20 * np.flatnonzero(group)[0]) if group.any() else None
              for group in sustained.T]
    return {**row, "pulse_window_sha256": checksum, "first_onset_ms": onsets}


def score(rows):
    labels = np.array([int(r["experience"]) for r in rows])
    people = np.array([r["participant"] for r in rows])
    participants = sorted(set(people))
    features = {"spread": [], "spread_and_sites": [], "spread_sites_and_order": []}
    for r in rows:
        onsets = r["first_onset_ms"]
        sites = [int(t is not None) for t in onsets]
        count = [sum(sites) / len(sites)]
        order = [int(np.sign(onsets[j] - onsets[i])) if sites[i] and sites[j] else 0
                 for i, j in GROUP_PAIRS]
        features["spread"].append(count)
        features["spread_and_sites"].append(count + sites)
        features["spread_sites_and_order"].append(count + sites + order)
    errors = {}
    for name, values in features.items():
        x = np.array(values)
        predictions = np.zeros(len(rows))
        for person in participants:
            test = people == person
            train_people = people[~test]
            runs = Counter(train_people)
            weights = np.array([1 / runs[s] for s in train_people])
            model = LogisticRegression(C=1, solver="lbfgs", tol=1e-10, max_iter=1000)
            model.fit(x[~test], labels[~test], sample_weight=weights)
            predictions[test] = model.predict_proba(x[test])[:, 1]
        squared_error = (predictions - labels) ** 2
        errors[name] = float(np.mean([squared_error[people == p].mean() for p in participants]))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bids", type=Path, help="OpenNeuro ds005620 v1.0.0 checkout")
    parser.add_argument("--cache", type=Path, help="Optional byte slices from the same EEG objects")
    args = parser.parse_args()
    cohort = table(ROOT / "results/phase61_included_runs.tsv")
    rows = [summarize_run(args.bids, r, args.cache) for r in cohort]
    print(json.dumps({"sensor_group_order": list(SENSOR_GROUPS), "runs": rows,
                      "participant_mean_brier": score(rows)}, indent=2))


if __name__ == "__main__":
    main()

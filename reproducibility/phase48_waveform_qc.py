"""Development-only QC for ds006171 sub-01 no-cue. Requires NumPy and MNE."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

import mne
import numpy as np


PRESENT = {11, 12, 21, 22}
CATCH = {31, 32}
RESPONSE = {124: 1, 125: 0}


def audit(bdf_path, events_path, *, collect_features=False, timing_review=None):
    raw = mne.io.read_raw_bdf(bdf_path, preload=False, verbose="ERROR")
    fs = raw.info["sfreq"]
    if fs != 1024 or raw.first_samp != 0:
        raise ValueError("Unexpected recording clock")
    with bdf_path.open("rb") as stream:
        header = stream.read(256)
    if header[:8] != b"\xffBIOSEMI" or raw.ch_names[-1] != "Status":
        raise ValueError("Unexpected BioSemi layout")
    # Preserve the low trigger byte, independently of MNE's stim-channel mask.
    records, channels, offset = int(header[236:244]), len(raw.ch_names), int(header[184:192])
    with bdf_path.open("rb") as stream:
        stream.seek(256 + 216 * channels)
        samples = [int(stream.read(8)) for _ in raw.ch_names]
    if set(samples) != {1024} or bdf_path.stat().st_size != offset + records * channels * 1024 * 3:
        raise ValueError("Unexpected BDF record layout")
    bdf = np.memmap(bdf_path, dtype="u1", mode="r", offset=offset,
                    shape=(records, channels, 1024, 3))
    status = bdf[:, -1, :, 0].ravel()
    with events_path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))

    counts = Counter()
    matches = []
    for row in rows:
        rounded_onset = round(float(row["onset"]) * fs)
        code = int(row["value"])
        sample = row["sample"]
        counts["event_rows"] += 1
        try:
            numeric = Decimal(sample)
            if not numeric.is_finite() or numeric != numeric.to_integral_value():
                raise ValueError("Sample must represent a finite integer")
            index = int(numeric) - 1
            counts["sample_numeric_rows"] += 1
        except InvalidOperation:
            index = ord(sample) - 1 if len(sample) == 1 else -1
            counts["sample_unicode_rows" if len(sample) == 1 else "sample_unreadable_rows"] += 1
        onset_delta = abs(index - rounded_onset)
        counts[f"sample_onset_delta_{onset_delta}_rows" if onset_delta <= 1 else
               "sample_onset_delta_over_one_rows"] += 1
        matched = (
            onset_delta <= 1 and 0 < index < len(status)
            and status[index] == code and status[index - 1] != code
        )
        counts["event_status_edges_matched" if matched else "event_status_edges_unmatched"] += 1
        matches.append((index, matched))
    if timing_review is not None:
        matches = timing_review(rows, matches, status, fs, counts)
    by_trial = defaultdict(list)
    for row, (index, matched) in zip(rows, matches, strict=True):
        by_trial[row["trial_number"]].append((index, int(row["value"]), row["subjective_r"],
                                             matched, row["gabor_contrast"]))

    # Define the engineering check using the standard BioSemi cap geometry only.
    montage = mne.channels.make_standard_montage("biosemi128")
    positions = montage.get_positions()["ch_pos"]
    posterior = sorted(positions, key=lambda name: positions[name][1])[:8]
    start_offset, stop_offset = round(0.8 * fs), round(0.1 * fs)
    time = np.arange(-start_offset, -stop_offset) / fs
    kernel = np.hanning(len(time)) * np.exp(-2j * np.pi * 10 * (time - time[-1]))
    power_kernels = np.hanning(len(time)) * np.exp(
        -2j * np.pi * np.arange(8, 14)[:, None] * (time - time[-1])
    )
    features = []
    lags = []
    feature_count = 0
    for trial in by_trial.values():
        targets = [entry for entry in trial if entry[1] in PRESENT | CATCH]
        if len(targets) != 1:
            continue
        target, code, label, target_match, contrast = targets[0]
        kind = "present" if code in PRESENT else "catch"
        counts[f"{kind}_targets"] += 1
        photos = [index for index, value, _, matched, _ in trial
                  if value == 128 and matched and 0 < index - target <= round(0.1 * fs)]
        if not target_match or len(photos) != 1:
            counts[f"{kind}_onset_unverified"] += 1
            continue
        onset = photos[0]
        responses = [(index, value) for index, value, _, matched, _ in trial
                     if value in RESPONSE and matched and index > onset]
        counts[f"{kind}_onset_verified"] += 1
        lags.append(onset - target)
        if len(responses) == 1:
            counts[f"{kind}_unique_matched_response"] += 1
            if label in {"0", "1"}:
                agreement = RESPONSE[responses[0][1]] == int(label)
                counts[f"{kind}_label_{'matches' if agreement else 'disagrees'}"] += 1
        if onset < start_offset:
            continue
        signal = raw.get_data(picks=posterior, start=onset - start_offset,
                              stop=onset - stop_offset)
        centered = signal.mean(axis=0)
        coefficient = (centered - centered.mean()) @ kernel
        finite_phase = np.isfinite(coefficient) and abs(coefficient) > 0
        feature_count += int(finite_phase)
        if not collect_features or not finite_phase:
            continue
        if len(responses) != 1 or label not in {"0", "1"} or RESPONSE[responses[0][1]] != int(label):
            continue
        counts[f"{kind}_verified_original_outcomes"] += 1
        if np.any(np.ptp(signal, axis=1) > 200e-6):
            counts[f"{kind}_artifact_excluded"] += 1
            continue
        strength = float(contrast) if kind == "present" else 0.0
        if not np.isfinite(strength):
            counts[f"{kind}_contrast_excluded"] += 1
            continue
        power = np.mean(np.abs(power_kernels @ (centered - centered.mean())) ** 2)
        if not np.isfinite(power) or power <= 0:
            counts[f"{kind}_power_excluded"] += 1
            continue
        phase = np.angle(coefficient)
        features.append([int(label), int(kind == "present"), strength, onset / fs,
                         float(np.log(power)), float(np.sin(phase)), float(np.cos(phase))])

    with bdf_path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    report = {
        "dataset": "OpenNeuro ds006171 v1.0.0, sub-01 no-cue",
        "status": "waveform feasibility and timing QC only",
        "bdf_sha256": digest,
        "bdf_bytes": bdf_path.stat().st_size,
        "events_sha256": hashlib.sha256(events_path.read_bytes()).hexdigest(),
        "sampling_hz": fs,
        "samples": int(raw.n_times),
        "channels_total": channels,
        "posterior_channels": posterior,
        "photodiode_lag_samples_min_median_max": [min(lags), float(np.median(lags)), max(lags)],
        "finite_prestimulus_coefficients": feature_count,
        "counts": dict(sorted(counts.items())),
    }
    return (report, features) if collect_features else report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bdf", type=Path)
    parser.add_argument("events", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.bdf, args.events), indent=2))

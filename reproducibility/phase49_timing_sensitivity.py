"""Recheck no-cue event timing on the Phase 48 development cohort."""
import argparse
import json
from collections import Counter
from pathlib import Path

import numpy as np

from phase48_development_alpha import summarize
from phase48_waveform_qc import audit


def review_timing(rows, strict, status, fs, counts):
    proposed = [index if matched else None for index, matched in strict]
    for i, row in enumerate(rows):
        if proposed[i] is not None:
            continue
        center = round(float(row["onset"]) * fs)
        code = int(row["value"])
        edges = [j for j in range(max(1, center - 1), min(len(status), center + 2))
                 if status[j] == code and status[j - 1] != code]
        if len(edges) == 1:
            proposed[i] = edges[0]
        else:
            counts["fallback_missing_edge" if not edges else "fallback_ambiguous"] += 1

    claimed = Counter(j for j in proposed if j is not None)
    following = np.full(len(rows), len(status))
    earliest = len(status)
    for i in reversed(range(len(rows))):
        following[i] = earliest
        if proposed[i] is not None:
            earliest = min(earliest, proposed[i])

    result = list(strict)
    latest = -1
    for i, edge in enumerate(proposed):
        if edge is None:
            continue
        if not strict[i][1]:
            if claimed[edge] > 1 or not latest < edge < following[i]:
                counts["fallback_conflict"] += 1
            else:
                result[i] = (edge, True)
                counts["fallback_accepted"] += 1
        latest = max(latest, edge)
    return result


def extract(subject, recording_dir, previous_path, output):
    bdf, events = recording_dir / "raw.bdf", recording_dir / "events.tsv"
    reference = json.loads(previous_path.read_text())
    qc, strict = audit(bdf, events, collect_features=True)
    if strict != reference["features"] or qc != reference["qc"]:
        raise ValueError("Strict features or QC did not reproduce for " + subject)
    revised_qc, revised = audit(bdf, events, collect_features=True, timing_review=review_timing)
    strict_rows = {tuple(row) for row in strict}
    revised_rows = {tuple(row) for row in revised}
    output.write_text(json.dumps({
        "features": revised, "qc": revised_qc,
        "previous_trials_lost": len(strict_rows - revised_rows),
        "new_trials": len(revised_rows - strict_rows),
    }) + "\n")


def analyze(strict_dir, revised_dir):
    ids = [f"{i:02}" for i in range(1, 25)]
    def load(directory):
        return {s: json.loads((directory / f"{s}.json").read_text()) for s in ids}
    strict, revised = load(strict_dir), load(revised_dir)
    before, after = summarize(strict), summarize(revised)
    if before["subjects"] != ids or after["subjects"] != ids:
        raise ValueError("All 24 participants must contribute to both models")
    counts = Counter()
    for item in revised.values():
        counts.update(item["qc"]["counts"])

    def short(result):
        return {k: v for k, v in result.items()
                if k in ("present_trials", "catch_trials", "hits", "false_alarms",
                         "mean_participant_log_loss", "comparisons", "participant_log_loss")}

    def interaction_gain(result):
        folds = result["participant_log_loss"]
        return np.array([folds[s]["report_phase"] - folds[s]["sensitivity_phase"] for s in ids])

    change = interaction_gain(after) - interaction_gain(before)
    draws = np.random.default_rng(49).choice(change, size=(10000, len(change))).mean(axis=1)
    return {
        "dataset": "ds006171 v1.0.0, no-cue, development subjects 01–24",
        "strict": short(before), "onset_fallback": short(after),
        "timing_counts": {k: v for k, v in sorted(counts.items())
                          if k.startswith(("event_", "fallback_"))},
        "change_in_sensitivity_gain": float(change.mean()),
        "descriptive_95pct_change": np.quantile(draws, [0.025, 0.975]).tolist(),
        "by_participant": {s: {
            "accepted_event_rows": revised[s]["qc"]["counts"].get("fallback_accepted", 0),
            "no_edge_in_window": revised[s]["qc"]["counts"].get("fallback_missing_edge", 0),
            "new_trials": revised[s]["new_trials"],
            "strict_trials_lost": revised[s]["previous_trials_lost"],
            "bdf_sha256": revised[s]["qc"]["bdf_sha256"],
            "events_sha256": revised[s]["qc"]["events_sha256"],
        } for s in ids},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    e = sub.add_parser("extract")
    e.add_argument("subject", choices=[f"{i:02}" for i in range(1, 25)])
    e.add_argument("recording_dir", type=Path)
    e.add_argument("strict_file", type=Path)
    e.add_argument("output", type=Path)
    a = sub.add_parser("analyze")
    a.add_argument("strict_dir", type=Path)
    a.add_argument("revised_dir", type=Path)
    args = parser.parse_args()
    if args.command == "extract":
        extract(args.subject, args.recording_dir, args.strict_file, args.output)
    else:
        print(json.dumps(analyze(args.strict_dir, args.revised_dir), indent=2))

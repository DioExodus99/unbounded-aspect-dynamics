#!/usr/bin/env python3
"""Audit only public ds006171 *development* event TSVs (subjects 01–24).

Requires Python 3.9+. No EEG waveform files are downloaded or opened.
This is a quality-control script, not a consciousness classifier.

Usage:
  python phase46_event_qc.py --self-test
  python phase46_event_qc.py --from-github --output phase46_qc.json
  python phase46_event_qc.py --bids-root ./ds006171 --output phase46_qc.json
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
from statistics import median
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

TASKS = ("nocue", "noninformative", "informative")
CATCH_MARKERS = {31, 32, 98, 99}
SOURCE = "https://raw.githubusercontent.com/nemarDatasets/on006171/main/"
COUNT_FIELDS = (
    "trials_total", "stimulus_present", "catch_trials", "labeled_present",
    "reported_seen", "reported_unseen", "missing_present_labels",
    "raw_response_recovery_candidates", "labeled_vs_raw_mismatch",
    "raw_response_missing", "duplicate_stimulus_markers", "photodiode_pairs",
    "catch_false_alarms", "catch_labeled", "catch_missing",
)


def number_or_none(raw):
    if raw is None or raw.strip().lower() in ("", "nan", "n/a", "na"):
        return None
    try:
        out = float(raw)
    except ValueError:
        return None
    return out if math.isfinite(out) else None


def git_blob_sha1(content):
    preamble = ("blob %s\0" % len(content)).encode("ascii")
    return hashlib.sha1(preamble + content).hexdigest()


def audit_tsv(data, subject, task):
    rows = csv.DictReader(io.StringIO(data.decode("utf-8-sig")), delimiter="\t")
    necessary = {"onset", "trial_type", "trial_number", "gabor_contrast", "subjective_r"}
    if not necessary.issubset(set(rows.fieldnames or [])):
        raise ValueError("Missing required BIDS TSV columns")
    groups = {}
    for r in rows:
        trial = r["trial_number"]
        if not trial or trial in ("0", "NaN"):
            continue
        try:
            marker = int(r["trial_type"])
            onset = float(r["onset"])
        except (ValueError, TypeError):
            continue
        group = groups.setdefault(trial, {"stimuli": [], "responses": [], "events": []})
        contrast = number_or_none(r["gabor_contrast"])
        if contrast is not None or marker in CATCH_MARKERS:
            group["stimuli"].append((contrast, r["subjective_r"], onset))
        if marker in (124, 125):
            group["responses"].append(1 if marker == 124 else 0)
        group["events"].append((marker, onset))

    out = {"subject": subject, "task": task, "available": True,
           "source_git_blob_sha1": git_blob_sha1(data)}
    out.update({k: 0 for k in COUNT_FIELDS})
    out["trials_total"] = len(groups)
    delays = []
    seen_contrasts, unseen_contrasts = [], []
    for group in groups.values():
        stimuli = group["stimuli"]
        if len(stimuli) != 1:
            if len(stimuli) > 1:
                out["duplicate_stimulus_markers"] += 1
            continue
        contrast, reported, stim_t = stimuli[0]
        label = 1 if reported == "1" else 0 if reported == "0" else None
        raw_response = group["responses"][0] if len(group["responses"]) == 1 else None
        if raw_response is None:
            out["raw_response_missing"] += 1
        if label is not None and raw_response is not None and label != raw_response:
            out["labeled_vs_raw_mismatch"] += 1

        if contrast is not None:
            out["stimulus_present"] += 1
            if label is None:
                out["missing_present_labels"] += 1
                if raw_response is not None:
                    out["raw_response_recovery_candidates"] += 1
            else:
                out["labeled_present"] += 1
                if label == 1:
                    out["reported_seen"] += 1
                    seen_contrasts.append(contrast)
                else:
                    out["reported_unseen"] += 1
                    unseen_contrasts.append(contrast)
        else:
            out["catch_trials"] += 1
            if label is None:
                out["catch_missing"] += 1
            else:
                out["catch_labeled"] += 1
                out["catch_false_alarms"] += label

        photo = sorted(t for m, t in group["events"]
                       if m == 128 and 0 <= t - stim_t < 0.2)
        if photo:
            out["photodiode_pairs"] += 1
            delays.append(1000 * (photo[0] - stim_t))

    out["photodiode_delay_median_ms"] = median(delays) if delays else None
    out["contrast_seen_mean"] = (sum(seen_contrasts) / len(seen_contrasts)
                                 if seen_contrasts else None)
    out["contrast_unseen_mean"] = (sum(unseen_contrasts) / len(unseen_contrasts)
                                   if unseen_contrasts else None)
    assert out["stimulus_present"] == (out["labeled_present"]
                                      + out["missing_present_labels"])
    assert out["labeled_present"] == (out["reported_seen"] + out["reported_unseen"])
    return out


def download_metadata(subject, task):
    relative = "sub-{0}/eeg/sub-{0}_task-{1}_events.tsv".format(subject, task)
    try:
        with urlopen(SOURCE + relative, timeout=30) as response:
            return response.read()
    except HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def analyze(bids_root=None):
    # Fixed exploratory-development subjects. Never inspect subjects 25–36.
    files = []
    for subject_id in range(1, 25):
        subject = "{:02d}".format(subject_id)
        for task in TASKS:
            if bids_root is None:
                data = download_metadata(subject, task)
            else:
                path = (Path(bids_root) / ("sub-" + subject) / "eeg" /
                        ("sub-" + subject + "_task-" + task + "_events.tsv"))
                data = path.read_bytes() if path.exists() else None
            if data is None:
                files.append({"subject": subject, "task": task, "available": False})
            else:
                files.append(audit_tsv(data, subject, task))

    available = [f for f in files if f["available"]]
    def total(rows):
        return {k: sum(f[k] for f in rows) for k in COUNT_FIELDS}

    summary = {
        "recordings_expected": 72, "recordings_found": len(available),
        "missing_recordings": [
            f["subject"] + "-" + f["task"] for f in files if not f["available"]],
        "overall": total(available),
        "by_task": {task: total([f for f in available if f["task"] == task])
                    for task in TASKS}
    }
    return {
        "dataset": "ds006171",
        "scope": "exploratory development event metadata only; heldout 25–36 not opened",
        "files": files, "summary": summary,
        "caution": ("Response marker candidates are not automatically authoritative "
                    "visibility labels; confirm the authors' codebook before recovery. "
                    "No EEG waveform analysis is performed.")
    }


def self_test():
    test = ("onset\tduration\ttrial_type\tsample\tvalue\ttrial_number\t"
            "gabor_contrast\tsubjective_r\tobjective_r\n"
            "1.0\t0.05\t11\t1\t11\t1\t0.03\t1\tNaN\n"
            "1.039\t0\t128\t2\t128\t1\tNaN\tNaN\tNaN\n"
            "1.5\t0\t124\t3\t124\t1\tNaN\tNaN\tNaN\n"
            "2.0\t0.05\t103\t4\t103\t2\t0.05\tNaN\tNaN\n"
            "2.039\t0\t128\t5\t128\t2\tNaN\tNaN\tNaN\n"
            "2.5\t0\t125\t6\t125\t2\tNaN\tNaN\tNaN\n"
            "3.0\t0\t99\t7\t99\t3\tNaN\t1\tNaN\n"
            "3.039\t0\t128\t8\t128\t3\tNaN\tNaN\tNaN\n"
            "3.5\t0\t124\t9\t124\t3\tNaN\tNaN\tNaN\n").encode()
    out = audit_tsv(test, "01", "noninformative")
    assert out["stimulus_present"] == 2
    assert out["reported_seen"] == 1
    assert out["reported_unseen"] == 0
    assert out["missing_present_labels"] == 1
    assert out["raw_response_recovery_candidates"] == 1
    assert out["catch_false_alarms"] == 1
    assert out["labeled_vs_raw_mismatch"] == 0
    assert out["photodiode_pairs"] == 3
    assert abs(out["photodiode_delay_median_ms"] - 39) < 0.00001
    print("Phase 46 synthetic parser test: PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--self-test", action="store_true")
    group.add_argument("--from-github", action="store_true")
    group.add_argument("--bids-root")
    parser.add_argument("--output", default="phase46_development_event_qc.json")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        report = analyze(None if args.from_github else args.bids_root)
        Path(args.output).write_text(json.dumps(report, indent=2) + "\n",
                                     encoding="utf-8")
        print("Saved", args.output, "; recordings found:",
              report["summary"]["recordings_found"])

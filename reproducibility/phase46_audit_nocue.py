#!/usr/bin/env python3
"""UAD Phase 46: reproducible development-only BIDS nocue event audit.

Reads only sub-01 through sub-24 of OpenNeuro ds006171 / NEMAR on006171.
Never reads held-out sub-25 through sub-36, nor noninformative/informative tasks.
Descriptive behavioral QC only: no EEG, phase, causal or consciousness outcome.

See notes/PHASE_46_PREDECLARED_EVENT_AUDIT.md and
notes/PHASE_46_AMENDMENT_A_CODEBOOK.md before interpreting the outputs.
Python 3.10+; standard library only.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

PRESENT = {11: "left", 12: "left", 21: "right", 22: "right"}
CATCH = {31, 32}
DEVELOPMENT_IDS = range(1, 25)


def read_integer(text):
    try:
        x = float(str(text).strip())
        return int(x) if math.isfinite(x) and x.is_integer() else None
    except (TypeError, ValueError, OverflowError):
        return None


def read_finite(text):
    try:
        x = float(str(text).strip())
        return x if math.isfinite(x) else None
    except (TypeError, ValueError, OverflowError):
        return None


def median(values):
    return statistics.median(values) if values else None


def audit_one(path, subject_id):
    data = Path(path).read_bytes()
    reader = csv.DictReader(data.decode("utf-8-sig").splitlines(), delimiter="\t")
    required = {"trial_number", "trial_type", "subjective_r", "gabor_contrast"}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError("Missing required TSV columns: " + str(required-set(reader.fieldnames or [])))
    groups = defaultdict(list)
    codes_count = defaultdict(int)
    n_rows = 0
    no_id = 0
    for row in reader:
        n_rows += 1
        k = read_integer(row["trial_number"])
        code = read_integer(row["trial_type"])
        if code is not None:
            codes_count[code] += 1
        if k is None:
            no_id += 1
        else:
            groups[k].append(row)

    o = {
        "subject": f"sub-{subject_id:02d}",
        "status": "parsed",
        "source_sha256": hashlib.sha256(data).hexdigest(),
        "event_rows": n_rows,
        "numbered_trials": len(groups),
        "unassigned_event_rows": no_id,
        "unclassified_trials": 0,
        "ambiguous_stimulus_trials": 0,
        "label_missing": 0,
        "label_conflict": 0,
        "contrast_missing": 0,
        "contrast_conflict": 0,
        "eligible_present": 0,
        "eligible_catch": 0,
        "present_seen": 0,
        "present_unseen": 0,
        "catch_seen": 0,
        "catch_unseen": 0,
        "event_code_counts": dict(sorted(codes_count.items()))
    }
    valid = []
    for trial, rows in sorted(groups.items()):
        codes = {read_integer(r["trial_type"]) for r in rows}
        pres = codes.intersection(PRESENT)
        catch = codes.intersection(CATCH)
        if not (len(pres) == 1 and not catch or len(catch) == 1 and not pres):
            o["ambiguous_stimulus_trials" if (pres or catch) else "unclassified_trials"] += 1
            continue
        labels = [read_integer(r["subjective_r"]) for r in rows]
        labels = [x for x in labels if x is not None]
        if any(x not in (0, 1) for x in labels) or len(set(labels)) > 1:
            o["label_conflict"] += 1
            continue
        if not labels:
            o["label_missing"] += 1
            continue
        y = labels[0]
        if catch:
            o["eligible_catch"] += 1
            o["catch_seen" if y else "catch_unseen"] += 1
            continue

        contrast = [read_finite(r["gabor_contrast"]) for r in rows]
        contrast = [x for x in contrast if x is not None]
        if not contrast:
            o["contrast_missing"] += 1
            continue
        if any(x < 0 or abs(x-contrast[0]) > 1e-10 for x in contrast):
            o["contrast_conflict"] += 1
            continue
        code = next(iter(pres))
        o["eligible_present"] += 1
        o["present_seen" if y else "present_unseen"] += 1
        valid.append({"trial": trial, "y": y,
                      "contrast": contrast[0], "hemifield": PRESENT[code]})

    o["seen_rate"] = o["present_seen"]/o["eligible_present"] if o["eligible_present"] else None
    o["catch_false_alarm_rate"] = (
        o["catch_seen"]/o["eligible_catch"] if o["eligible_catch"] else None)
    valid.sort(key=lambda row: row["trial"])
    k = len(valid)//2
    o["second_minus_first_seen_rate"] = (
        sum(r["y"] for r in valid[k:])/len(valid[k:])
        - sum(r["y"] for r in valid[:k])/len(valid[:k])
        if k and len(valid[k:]) else None)

    strata = []
    for hemifield in ("left", "right"):
        part = [r for r in valid if r["hemifield"] == hemifield]
        if len(part) < 8 or len({r["y"] for r in part}) < 2:
            continue
        threshold = median([r["contrast"] for r in part])
        lo = [r["y"] for r in part if r["contrast"] < threshold]
        hi = [r["y"] for r in part if r["contrast"] > threshold]
        if not lo or not hi:
            continue
        low_rate, high_rate = sum(lo)/len(lo), sum(hi)/len(hi)
        strata.append({
            "subject": o["subject"], "hemifield": hemifield,
            "n_low": len(lo), "n_high": len(hi),
            "median_contrast": threshold,
            "seen_rate_low": low_rate, "seen_rate_high": high_rate,
            "high_minus_low": high_rate - low_rate
        })
    return o, strata


def analyze(bids_root):
    records, strata = [], []
    for number in DEVELOPMENT_IDS:
        name = f"sub-{number:02d}"
        path = Path(bids_root)/name/"eeg"/f"{name}_task-nocue_events.tsv"
        if not path.is_file():
            records.append({"subject": name, "status": "missing_nocue_tsv"})
            continue
        try:
            report, contrasts = audit_one(path, number)
        except (UnicodeError, OSError, ValueError) as error:
            records.append({"subject": name, "status": "parse_failure",
                            "reason": str(error)})
            continue
        records.append(report)
        strata.extend(contrasts)
    success = [r for r in records if r["status"] == "parsed"]
    keys = ("event_rows", "numbered_trials", "unclassified_trials",
            "ambiguous_stimulus_trials", "label_missing", "label_conflict",
            "contrast_missing", "contrast_conflict", "eligible_present",
            "eligible_catch", "present_seen", "present_unseen",
            "catch_seen", "catch_unseen")
    summary = {key: sum(r[key] for r in success) for key in keys}
    summary.update({
        "parsed_subjects": len(success),
        "missing_subjects": len(records)-len(success),
        "present_seen_rate": summary["present_seen"]/summary["eligible_present"] if summary["eligible_present"] else None,
        "catch_false_alarm_rate": summary["catch_seen"]/summary["eligible_catch"] if summary["eligible_catch"] else None,
        "n_valid_contrast_strata": len(strata),
        "median_high_minus_low_seen_rate": median([s["high_minus_low"] for s in strata]),
        "median_second_minus_first_seen_rate": median([
            r["second_minus_first_seen_rate"] for r in success
            if r["second_minus_first_seen_rate"] is not None]),
        "subjects_with_100_or_more_missing_labels": [
            r["subject"] for r in success if r["label_missing"] >= 100]
    })
    return {
        "phase": 46,
        "dataset": "OpenNeuro ds006171 / NEMAR on006171",
        "subset": "sub-01 to sub-24, nocue only",
        "reserved_heldout_sub25_to_36_unread": True,
        "raw_eeg_waveforms_tested": False,
        "neural_phase_measured": False,
        "consciousness_mechanism_established": False,
        "results_are_descriptive_not_causal": True,
        "summary": summary, "subject_qc": records,
        "contrast_strata": strata
    }


def self_test():
    assert read_integer("3.0") == 3
    assert read_integer("nan") is None
    assert read_finite("NaN") is None
    from tempfile import TemporaryDirectory
    header = "onset\tduration\ttrial_type\tsample\tvalue\ttrial_number\tgabor_contrast\tsubjective_r\tobjective_r\n"
    rows = [
        "0\t0\t128\t0\t128\t0\tNaN\tNaN\tNaN",
        "1\t0.05\t11\t1\t11\t1\t0.1\t0\tNaN",
        "1.1\t0\t128\t2\t128\t1\tNaN\tNaN\tNaN",
        "2\t0.05\t22\t3\t22\t2\t0.2\t1\tNaN",
        "3\t0.05\t31\t4\t31\t3\tNaN\t1\tNaN",
        "4\t0.05\t11\t5\t11\t4\t0.1\tNaN\tNaN",
        "5\t0.05\t11\t6\t11\t5\t0.1\t0\tNaN"
    ]
    with TemporaryDirectory() as tmp:
        file = Path(tmp)/"synthetic.tsv"
        file.write_text(header+"\n".join(rows)+"\n",encoding="utf-8")
        r, _ = audit_one(file, 1)
        assert r["eligible_present"] == 3 and r["present_seen"] == 1, r
        assert r["present_unseen"] == 2, r
        assert r["eligible_catch"] == 1 and r["catch_seen"] == 1, r
        assert r["label_missing"] == 1 and r["unclassified_trials"] == 1, r
    print("Phase 46 behavioral TSV parser checks: PASS")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--bids-root", type=Path)
    ap.add_argument("--output", type=Path)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    self_test()
    if not args.self_test:
        if args.bids_root is None:
            ap.error("--bids-root required")
        output = json.dumps(analyze(args.bids_root), indent=2, ensure_ascii=False)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(output+"\n", encoding="utf-8")
        else:
            print(output)

#!/usr/bin/env python3
"""UAD Phase 46: verify public ds006171 behavioral response-trigger reconstruction.

Input: a locally downloaded BIDS copy of ds006171 / NEMAR on006171.
Scope is explicitly restricted to the exploratory development participants
sub-01 through sub-24; the held-out group 25-36 is NOT read.

The raw EEG BDF waveform files are neither required nor inspected.
Only trial event metadata are analyzed. Standard-library Python 3.10+.
"""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

TASKS = ("nocue", "noninformative", "informative")
CATCH_CODES = {"31", "32", "98", "99"}  # 98/99 tentative; confirm codebook!
SEEN_CODE = "124"
UNSEEN_CODE = "125"
REQUIRED_COLUMNS = {"trial_number", "trial_type", "gabor_contrast", "subjective_r"}


def is_finite_contrast(text):
    try:
        return math.isfinite(float(text))
    except (TypeError, ValueError, OverflowError):
        return False


def is_label(text):
    return text in ("0", "1")


def read_event_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if not REQUIRED_COLUMNS.issubset(set(reader.fieldnames or [])):
            raise ValueError(f"Missing BIDS columns in {path}: {reader.fieldnames}")
        return list(reader)


def audit_event_rows(rows):
    responses = defaultdict(list)
    for event in rows:
        trial_id = event["trial_number"]
        code = event["trial_type"]
        if code in (SEEN_CODE, UNSEEN_CODE):
            responses[trial_id].append("1" if code == SEEN_CODE else "0")

    def audit_subset(subset):
        result = dict(
            rows=len(subset),
            existing_labels=0,
            agreement_with_response_marker=0,
            mismatches=0,
            existing_without_unique_marker=0,
            missing_in_subjective_field=0,
            recovered_labels=0,
            unresolved_labels=0,
            seen_after_reconstruction=0,
            unseen_after_reconstruction=0,
        )
        for event in subset:
            reported = event["subjective_r"]
            marker_list = responses.get(event["trial_number"], [])
            raw_label = marker_list[0] if len(marker_list) == 1 else None
            if is_label(reported):
                result["existing_labels"] += 1
                if raw_label is None:
                    result["existing_without_unique_marker"] += 1
                elif reported == raw_label:
                    result["agreement_with_response_marker"] += 1
                else:
                    result["mismatches"] += 1
            else:
                result["missing_in_subjective_field"] += 1
                if raw_label is None:
                    result["unresolved_labels"] += 1
                else:
                    result["recovered_labels"] += 1

            final_label = reported if is_label(reported) else raw_label
            if final_label == "1":
                result["seen_after_reconstruction"] += 1
            elif final_label == "0":
                result["unseen_after_reconstruction"] += 1

        assert (result["existing_labels"] + result["missing_in_subjective_field"]
                == result["rows"])
        assert (result["recovered_labels"] + result["unresolved_labels"]
                == result["missing_in_subjective_field"])
        assert (result["seen_after_reconstruction"]
                + result["unseen_after_reconstruction"]
                + result["unresolved_labels"] == result["rows"])
        return result

    present = [e for e in rows if is_finite_contrast(e["gabor_contrast"])]
    possible_catch = [e for e in rows if e["trial_type"] in CATCH_CODES]
    if set(map(id, present)).intersection(map(id, possible_catch)):
        raise ValueError("Unexpected overlap between stimulus and candidate catch events")
    return {
        "stimulus_present": audit_subset(present),
        "candidate_catch": audit_subset(possible_catch),
        "unique_response_marker_trials": len(responses),
        "trials_with_multiple_response_markers":
            sum(len(markers) != 1 for markers in responses.values()),
    }


def audit_folder(root, start=1, end=24):
    if start < 1 or end > 24 or start > end:
        raise ValueError("Only development subjects 01..24 are permitted")
    entries = []
    for number in range(start, end + 1):
        subject = f"{number:02}"
        for task in TASKS:
            relpath = (f"sub-{subject}/eeg/"
                       f"sub-{subject}_task-{task}_events.tsv")
            path = root / relpath
            if not path.is_file():
                entries.append({"subject": subject, "task": task,
                                "status": "not_accessible", "path": relpath})
                continue
            d = audit_event_rows(read_event_rows(path))
            entries.append({"subject": subject, "task": task,
                            "status": "read", "path": relpath, **d})
    return entries


def total(entries, section, key):
    return sum(x.get(section, {}).get(key, 0)
               for x in entries if x.get("status") == "read")


def summarize(entries):
    categories = list(TASKS)
    categories.append("all")
    tasks = {}
    for task in categories:
        selected = [x for x in entries if x.get("status") == "read"
                    and (x["task"] == task or task == "all")]
        total_present = total(selected, "stimulus_present", "rows")
        tasks[task] = {
            "files": len(selected),
            "present": total_present,
            "existing_labels": total(selected, "stimulus_present", "existing_labels"),
            "verified_agreement": total(selected, "stimulus_present",
                                        "agreement_with_response_marker"),
            "disagreements": total(selected, "stimulus_present", "mismatches"),
            "recovered": total(selected, "stimulus_present", "recovered_labels"),
            "unresolved": total(selected, "stimulus_present", "unresolved_labels"),
            "seen": total(selected, "stimulus_present",
                          "seen_after_reconstruction"),
            "unseen": total(selected, "stimulus_present",
                            "unseen_after_reconstruction"),
            "candidate_catch": total(selected, "candidate_catch", "rows"),
        }
        tasks[task]["labeled_seen_fraction"] = (
            tasks[task]["seen"] / (total_present - tasks[task]["unresolved"])
            if total_present > tasks[task]["unresolved"] else None)
    return {
        "phase": 46,
        "dataset": "ds006171",
        "development_only": True,
        "heldout_test_subjects_25_to_36_read": False,
        "raw_EEG_waveforms_read": False,
        "recordings_attempted": len(entries),
        "recordings_missing": [
            {"subject": x["subject"], "task": x["task"]}
            for x in entries if x.get("status") != "read"],
        "summary": tasks,
        "notes": [
            "Original subjective_r blanks can often be recovered from 124/125 response"
            " marker events matched by trial_number.",
            "No neuronal phase, power or consciousness mechanism is measured here.",
            "Codes 98 and 99 (candidate catches) need author confirmation.",
            "Nonnumeric sample column is deliberately ignored; use correctly"
            " calibrated onsets/photodiode timing for any later waveform study.",
        ],
    }


def self_test():
    def row(number, code, contrast="NaN", subjective="NaN"):
        return {
            "trial_number": str(number), "trial_type": str(code),
            "gabor_contrast": str(contrast), "subjective_r": str(subjective)
        }
    synthetic = [
        row(1, 11, 0.03, 1), row(1, 124),
        row(2, 22, 0.02), row(2, 125),
        row(3, 31), row(3, 124),
        row(4, 12, 0.01),
    ]
    result = audit_event_rows(synthetic)
    p = result["stimulus_present"]
    c = result["candidate_catch"]
    assert (p["rows"], p["existing_labels"], p["recovered_labels"],
            p["unresolved_labels"], p["seen_after_reconstruction"],
            p["unseen_after_reconstruction"]) == (3, 1, 1, 1, 1, 1)
    assert p["agreement_with_response_marker"] == 1
    assert c["recovered_labels"] == 1
    assert is_finite_contrast("0.020") and not is_finite_contrast("NaN")
    assert not is_finite_contrast("")
    assert is_label("0") and is_label("1") and not is_label("NaN")
    try:
        audit_folder(Path("."), 25, 36)
    except ValueError:
        pass
    else:
        raise AssertionError("Heldout access must be rejected")
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path,
                        help="Path to locally downloaded ds006171 BIDS clone")
    parser.add_argument("--output", type=Path,
                        help="Output JSON path, defaults to stdout")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    self_test()
    if args.self_test:
        print("Phase 46 synthetic parser self-test: PASS")
    else:
        if args.root is None:
            parser.error("Supply --root with the local ds006171 BIDS clone")
        report = summarize(audit_folder(args.root))
        content = json.dumps(report, indent=2, sort_keys=True) + "\n"
        if args.output:
            args.output.write_text(content, encoding="utf-8")
            print(f"Wrote {args.output}")
        else:
            print(content)

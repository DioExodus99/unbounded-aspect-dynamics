"""Reconcile the ds005273 development EEG markers with complete OSF behavioral blocks."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

DEVELOPMENT = tuple(n for n in range(10, 33) if n != 17)
OUTCOMES = {55, 56, 57, 58, 59}
REPORT = {("Present", "1"): 55, ("Absent", "0"): 56,
          ("Absent", "1"): 57, ("Present", "0"): 59}


def read_eeg(root, n):
    with (root / f"sub-{n}.tsv").open(encoding="utf-8-sig") as stream:
        markers = []
        for row in csv.DictReader(stream, delimiter="\t"):
            code = re.fullmatch(r"Stimulus/S\s*(\d+)", row["trial_type"])
            if code:
                markers.append((int(code[1]), int(row["sample"])))
    header = (root / f"sub-{n}.vhdr").read_text(encoding="utf-8-sig", errors="replace")
    interval_us = float(re.search(r"(?m)^SamplingInterval=([\d.]+)", header)[1])
    if n == 27:
        marker_file = (root / "sub-27.vmrk").read_text(encoding="utf-8-sig")
        original = [(int(code), int(position) - 1) for code, position in
                    re.findall(r"(?m)^Mk\d+=Stimulus,S\s*(\d+),(\d+),", marker_file)]
        if original != markers:
            raise ValueError("Participant 27 BrainVision and BIDS stimulus markers disagree")
    start = [i for i, (code, _) in enumerate(markers) if code == 10]
    trials = []
    for a, b in zip(start, start[1:] + [len(markers)]):
        segment = [code for code, _ in markers[a:b]]
        design = tuple(code for code in segment if code in (70, 71, 74, 75, 76, 77))
        outcome = [code for code in segment if code in OUTCOMES]
        label = outcome[0] if len(outcome) == 1 else ("multiple" if outcome else None)
        trials.append((design, label, markers[a][1] * interval_us / 1000))
    return trials


def behavior_blocks(path):
    """Use the recorded block closing frames, discarding separate titration runs."""
    blocks = []
    current = []
    text = path.read_text(encoding="utf-16")
    for frame in re.findall(r'\*\*\* LogFrame Start \*\*\*(.*?)\*\*\* LogFrame End \*\*\*', text, re.S):
        fields = dict(tuple(item.strip() for item in line.split(":", 1))
                      for line in frame.splitlines() if ":" in line)
        if fields.get("Procedure") == "TrialProc" and fields.get("Running") == "ExpList":
            current.append(fields)
        if fields.get("Procedure") == "ExpProc" and current:
            block_types = {"Experimental": "71", "Localizer": "70"}
            blocks.append((block_types[fields["BlockType"]], current))
            current = []
    if current:
        raise ValueError(f"Unclosed trial block in {path.name}")
    return blocks


def design_signature(row):
    return tuple(int(row[key]) for key in ("BlockTypeTag", "TiltTag", "PresenceTag") if row.get(key))


def verified_prefix(root, n, eeg):
    """Resolve early exports by testing both candidates against the stimulus sequence and clock."""
    if n not in (10, 11):
        return str(n), 5
    signatures = [trial[0] for trial in eeg]
    candidates = []
    for prefix, sessions in (("001", 5), ("002", 6)):
        supported = 0
        tested = 0
        for session in range(1, sessions + 1):
            for block_type, block in behavior_blocks(root / f"EEG_Decoding-{prefix}-{session}.txt"):
                if block_type == "71":
                    tested += len(block)
                    if match_block(block, eeg, signatures) is not None:
                        supported += len(block)
        if supported == tested == 600:
            candidates.append((prefix, sessions))
    if len(candidates) != 1:
        raise ValueError(f"Cannot identify a unique complete behavioral export for sub-{n}")
    return candidates[0]


def match_block(block, eeg, signatures):
    if len(block) != 60 or any(row.get("BlockTypeTag") != "71" for row in block):
        return None
    target = [design_signature(row) for row in block]
    starts = [i for i in range(len(eeg) - len(block) + 1)
              if signatures[i] == target[0] and signatures[i:i+len(block)] == target]
    if len(starts) != 1:
        return None
    start = starts[0]
    offsets = [eeg[start + k][2] - int(row["Gabor.OnsetTime"]) for k, row in enumerate(block)]
    spread = max(offsets) - min(offsets)
    if spread > 25:
        return None
    return start, spread


def check_subject(root, n):
    eeg = read_eeg(root, n)
    signatures = [trial[0] for trial in eeg]
    exp = {i for i, signature in enumerate(signatures) if 71 in signature}
    counts = Counter(eeg[i][1] for i in exp)
    out = {"experimental_markers": len(exp), "code58": counts[58], "no_outcome": counts[None],
           "multiple_outcomes": counts["multiple"],
           "mixed_localizer_and_experimental": sum(70 in signatures[i] for i in exp),
           "present_seen": counts[55], "present_unseen": counts[59],
           "absent_seen": counts[57], "absent_unseen": counts[56]}
    prefix, sessions = verified_prefix(root, n, eeg)
    out["behavioral_file_prefix"] = prefix
    matched = set()
    windows = []
    stats = Counter()
    contrasts = Counter()
    last_end = 0
    for session in range(1, sessions + 1):
        path = root / f"EEG_Decoding-{prefix}-{session}.txt"
        for index, (block_type, block) in enumerate(behavior_blocks(path), 1):
            if block_type != "71":
                continue
            stats["behavioral_trials"] += len(block)
            match = match_block(block, eeg, signatures)
            if match is None:
                stats["unmatched_blocks"] += 1
                continue
            start, spread = match
            if start < last_end:
                stats["unmatched_blocks"] += 1
                continue
            last_end = start + len(block)
            windows.append({"session": session, "block": index, "first_eeg_trial_one_based": start + 1,
                            "offset_range_ms": round(spread, 3)})
            for k, row in enumerate(block):
                i = start + k
                matched.add(i)
                eeg_code = eeg[i][1]
                tag = int(row["RespAwarTag"]) if row.get("RespAwarTag") else None
                stats["matched"] += 1
                stats["tag_agreements"] += eeg_code == tag
                stats["both_58"] += eeg_code == tag == 58
                stats["both_58_behavioral_task_error"] += eeg_code == tag == 58 and row["TaskError"] == "1"
                stats["both_58_without_binary_seen"] += eeg_code == tag == 58 and row.get("Seen") not in ("0", "1")
                expected = REPORT.get((row["TargetPresence"], row["Seen"]))
                if eeg_code == tag and eeg_code in (55, 56, 57, 59) and eeg_code == expected:
                    stats["valid_report_agreements"] += 1
                    stats[f"valid_report_code_{eeg_code}"] += 1
                    if row["TargetPresence"] == "Present" and row.get("Contrast"):
                        contrasts[str(float(row["Contrast"]))] += 1
                stats["valid_report_with_task_error"] += (eeg_code == tag and eeg_code in (55, 56, 57, 59)
                                                         and row["TaskError"] == "1")
    out["alignment"] = {**dict(stats), "unmatched_experimental_eeg": len(exp - matched),
                        "valid_present_contrast_values": dict(sorted(contrasts.items())),
                        "largest_accepted_within_block_offset_range_ms":
                            max((w["offset_range_ms"] for w in windows), default=None)}
    if n == 27:
        out["localizer_markers"] = sum(70 in signature for signature in signatures)
        out["alignment"]["block_windows"] = windows
        out["alignment"]["unmatched_experimental_eeg_ordinals_one_based"] = sorted(i+1 for i in exp-matched)
        out["bids_vs_brainvision_stimulus_codes_and_samples_identical"] = True
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    root = parser.parse_args().data
    manifest = Path(__file__).with_name("phase352_sources.tsv")
    with manifest.open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            with (root / row["filename"]).open("rb") as source:
                if hashlib.file_digest(source, "sha256").hexdigest() != row["sha256"]:
                    raise ValueError(f"Unexpected input contents: {row['filename']}")
    people = {f"sub-{n}": check_subject(root, n) for n in DEVELOPMENT}
    totals = Counter()
    paired = Counter()
    for person in people.values():
        totals.update({k: v for k, v in person.items() if type(v) is int and k != "localizer_markers"})
        paired.update({k: v for k, v in person.get("alignment", {}).items()
                       if isinstance(v, int)})
    print(json.dumps({"eeg_development_totals": dict(totals), "paired_totals": dict(paired),
                      "by_record": people}, indent=2))


if __name__ == "__main__":
    main()

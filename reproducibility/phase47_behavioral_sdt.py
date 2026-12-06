#!/usr/bin/env python3
"""Phase 47: exploratory behavioral SDT from Phase 46 event-recovery summaries.

This script does NOT load EEG waveforms or prove consciousness causation.
Source: public ds006171 event TSVs, development subjects 01-24 only.
No-cue and informative tasks use documented 31/32 catch codes.
Candidate recovered 124/125 labels are post-hoc sensitivity data pending
original-author alignment verification. Original Phase 46 primary untouched.
Python 3.10+, standard library only.
"""
import argparse
import json
from pathlib import Path
from statistics import NormalDist

WINDOWS = ("01_04", "05_08", "09_12", "13_16", "17_20", "21_24")
MASK = (1 << 32) - 1
NORMAL = NormalDist()
SEED = 20261206
RANGE = (1, 24)
N_BOOT = 10000


def corrected_rate(successes, failures):
    if successes < 0 or failures < 0 or successes + failures == 0:
        raise ValueError("Nonempty nonnegative counts required")
    return (successes + 0.5) / (successes + failures + 1)


def individual_sdt(row):
    pres, cat = row["present"], row["candidate_catch"]
    hit, miss = pres["reconstructed_seen"], pres["reconstructed_unseen"]
    fa, cr = cat["reconstructed_seen"], cat["reconstructed_unseen"]
    if hit + miss + pres["still_unresolved"] != pres["present"]:
        raise ValueError("Present trials do not sum")
    if fa + cr + cat["still_unresolved"] != cat["present"]:
        raise ValueError("Catch trials do not sum")
    nt, nc = hit + miss, fa + cr
    h, f = corrected_rate(hit, miss), corrected_rate(fa, cr)
    zh, zf = NORMAL.inv_cdf(h), NORMAL.inv_cdf(f)
    return {
        "subject": row["subject"], "task": row["task"],
        "hit": hit, "miss": miss, "false_alarm": fa, "correct_rejection": cr,
        "present_labeled": nt, "catch_labeled": nc,
        "include": nt >= 350 and nc >= 38,
        "hit_rate": hit / nt, "false_alarm_rate": fa / nc,
        "d_prime": zh - zf,
        "criterion": -(zh + zf) / 2,
    }


def xorshift32(current):
    current ^= (current << 13) & MASK
    current &= MASK
    current ^= current >> 17
    current &= MASK
    current ^= (current << 5) & MASK
    return current & MASK


def percentile(values, p):
    ordered = sorted(values)
    if not ordered:
        raise ValueError("Cannot take percentile of empty data")
    at = (len(ordered) - 1) * p
    j = int(at)
    return ordered[j] * (1 - (at - j)) + ordered[min(j + 1, len(ordered) - 1)] * (at - j)


def mean(xs):
    if not xs:
        raise ValueError("Cannot calculate mean of empty values")
    return sum(xs) / len(xs)


def paired_summary(paired, draws=N_BOOT, seed=SEED):
    out_d, out_c = [], []
    state = seed & MASK
    for _ in range(draws):
        acc_d, acc_c = 0.0, 0.0
        for _ in range(len(paired)):
            state = xorshift32(state)
            sampled = paired[int((state / 4294967296.0) * len(paired))]
            acc_d += sampled["delta_d_prime"]
            acc_c += sampled["delta_criterion"]
        out_d.append(acc_d / len(paired))
        out_c.append(acc_c / len(paired))
    return {
        "dprime_mean_delta": mean([r["delta_d_prime"] for r in paired]),
        "criterion_mean_delta": mean([r["delta_criterion"] for r in paired]),
        "bootstrap_95pct_dprime": [percentile(out_d, .025), percentile(out_d, .975)],
        "bootstrap_95pct_criterion": [percentile(out_c, .025), percentile(out_c, .975)],
        "bootstrap_replicates": draws, "seed": seed
    }


def from_recovery_jsons(directory):
    rows = []
    for window in WINDOWS:
        path = directory / f"phase46_response_recovery_{window}.json"
        if not path.is_file():
            raise FileNotFoundError(path)
        obj = json.loads(path.read_text(encoding="utf-8"))
        for row in obj["entries"]:
            if row["status"] != "read" or row["task"] not in ("nocue", "informative"):
                continue
            if not row["subject"].isdigit() or not RANGE[0] <= int(row["subject"]) <= RANGE[1]:
                raise ValueError("Held-out subject encountered; stop analysis")
            rows.append(individual_sdt(row))
    return rows


def analyze(rows):
    by = {}
    for row in rows:
        by.setdefault(row["subject"], {})[row["task"]] = row
    paired = []
    for subject, x in sorted(by.items()):
        if "nocue" not in x or "informative" not in x:
            continue
        a, b = x["nocue"], x["informative"]
        if not (a["include"] and b["include"]):
            continue
        paired.append({
            "subject": subject, "dprime_nocue": a["d_prime"],
            "dprime_informative": b["d_prime"],
            "criterion_nocue": a["criterion"],
            "criterion_informative": b["criterion"],
            "delta_d_prime": b["d_prime"] - a["d_prime"],
            "delta_criterion": b["criterion"] - a["criterion"],
        })
    if not paired:
        raise ValueError("No eligible paired participants")

    matched = set(x["subject"] for x in paired)
    group = {}
    for task in ("nocue", "informative"):
        selected = [x for x in rows if x["subject"] in matched and x["task"] == task]
        group[task] = {
            "participant_mean_hit_rate": mean([x["hit_rate"] for x in selected]),
            "participant_mean_false_alarm_rate": mean([x["false_alarm_rate"] for x in selected]),
            "participant_mean_d_prime": mean([x["d_prime"] for x in selected]),
            "participant_mean_criterion": mean([x["criterion"] for x in selected])
        }
    return {
        "phase": 47, "dataset": "ds006171", "source": "Phase 46 candidate response marker sensitivity data",
        "participant_count": len(paired), "participants": sorted(matched),
        "paired_subject_results": paired, "task_metrics": group,
        "paired_differences": paired_summary(paired),
        "no_EEG_waveforms_analyzed": True, "no_causal_or_phenomenal_inference": True,
        "author_codebook_verification_pending": True,
    }


def self_test():
    assert abs(NORMAL.inv_cdf(.975) - 1.959963984540054) < 1e-12
    assert corrected_rate(0, 40) > 0
    assert corrected_rate(40, 0) < 1
    r1 = {"subject": "01", "task": "nocue",
          "present": {"present": 360, "reconstructed_seen": 180,
                      "reconstructed_unseen": 180, "still_unresolved": 0},
          "candidate_catch": {"present": 40, "reconstructed_seen": 4,
                              "reconstructed_unseen": 36, "still_unresolved": 0}}
    r2 = json.loads(json.dumps(r1))
    r2["task"] = "informative"
    v1, v2 = individual_sdt(r1), individual_sdt(r2)
    report = analyze([v1, v2])
    assert report["participant_count"] == 1
    assert abs(report["paired_differences"]["dprime_mean_delta"]) < 1e-12
    assert abs(report["paired_differences"]["criterion_mean_delta"]) < 1e-12
    assert report["paired_differences"]["bootstrap_95pct_dprime"] == [0.0, 0.0]
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--results-dir", type=Path, default=Path("results"))
    ap.add_argument("--output", type=Path)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    self_test()
    if args.self_test:
        print("Phase 47 synthetic test: PASS")
    else:
        result = analyze(from_recovery_jsons(args.results_dir))
        content = json.dumps(result, indent=2) + "\n"
        if args.output:
            args.output.write_text(content, encoding="utf-8")
            print("Wrote", args.output)
        else:
            print(content)

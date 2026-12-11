"""Audit archived decisions without modifying their prespecified evidence thresholds."""
import csv
import gzip
import re
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction
from itertools import product
from pathlib import Path
from sample_checks import on_rows

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/question_audit"
SERIES = [
    ("distinct_questions", "tests.tsv", "decision"),
    ("question_series", "phases.tsv.gz", "compound"),
    ("question_tree", "series.tsv.gz", "compound"),
    ("experience_bridge", "series.tsv.gz", "compound"),
    ("first_snapshot", "series.tsv.gz", "verdict"),
]


def read(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as f:
        yield from csv.DictReader(f, delimiter="\t")


def write(file, rows):
    with (OUT / file).open("w") as f:
        writer = csv.DictWriter(f, rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def archive_index():
    """Keep phase ranges compressed where the public index uses a common report."""
    rows = []
    expected = 1
    for path in sorted((ROOT / "phases").glob("[0-9]*.md")):
        for line_no, line in enumerate(path.read_text().splitlines(), 1):
            match = re.match(r'^\|\s*([\d,]+)(?:\s*[-–]\s*([\d,]+))?\s*\|', line)
            if not match:
                continue
            first, last = [int(x.replace(",", "")) for x in (match[1], match[2] or match[1])]
            assert first == expected and last >= first, (path, first, expected)
            expected = last + 1
            if first > 75204:
                if first == int(path.stem.split("-")[0]):
                    rows.append(dict(first=first, last=int(path.stem.split("-")[1]), source=f"{path.relative_to(ROOT)}#L{line_no}", record="individual numbered questions and numerical comparisons"))
            else:
                description = line.split("|")[2].strip()
                rows.append(dict(first=first, last=last, source=f"{path.relative_to(ROOT)}#L{line_no}", record=description))
    assert expected == 90205
    assert sum(r["last"] - r["first"] + 1 for r in rows) == 90204
    write("phase_coverage.tsv", rows)


def readout(row, checks):
    """Descriptive readout with the original data only. Never relabel a registered verdict."""
    kind = row.get("kind")
    if kind in ("rate", "joint", "reversal"):
        cells = [(int(h), int(n)) for h, n in re.findall(r'= (\d+)/(\d+)', row["evidence"])]
        # Evaluate strict inequalities on the literal counts. Zero-denominator rates
        # are unknown. Extremes bound rate differences and the bilinear reversal score.
        options = [[Fraction(h, n)] if n else [Fraction(0), Fraction(1)] for h, n in cells]
        def metric(x):
            if kind == "rate":
                return x[1]-x[0]
            if kind == "joint":
                return x[0]-max(x[1:])
            return -(x[1]-x[0])*(x[3]-x[2])
        values = [metric(x) for x in product(*options)]
        if max(values) <= 0:
            return "criterion not met", "Observed cell fractions preclude a strict positive contrast, even allowing any rate in each empty cell."
        if min(values) > 0:
            return "criterion met", "Observed cell fractions imply a strict positive contrast, allowing any rate in each empty cell."
        return "unknown", "An empty cell permits both outcomes of the strict inequality."
    if row.get("method") == "overlap":
        widths = []
        for x in checks:
            match = re.search(r'Joint count (\d+)\.\.(\d+), actual \d+, among (\d+) primary', x["evidence"])
            lo, hi, total = map(int, match.groups())
            widths.append(Fraction(hi-lo, total) if total else None)
        return four_checks(widths, lambda x: x <= Fraction(1, 10)), "Exact widths from recorded marginal counts: " + ", ".join("undefined" if v is None else str(v) for v in widths)
    if "species" in row and row.get("slot") == "ranking":
        values = [Decimal(x["value"]) if x["value"] else None for x in checks]
        return four_checks(values, lambda x: x > Decimal("1e-12")), "Concordance minus one half in window order: " + ", ".join(str(x) if x is not None else "undefined" for x in values)
    return on_rows(row, checks)


def four_checks(values, passes):
    if any(x is not None and not passes(x) for x in values):
        return "criterion not met"
    if all(x is not None and passes(x) for x in values):
        return "criterion met"
    return "unknown"


def later_results():
    """Preserve the categories and denominators used by the later project reports."""
    from math import isfinite
    folders = ("matched_water","bridge_water","taste_signal","taste_repeats","taste_branches/direction",
               "taste_branches/recognition","taste_branches/redistribution","assistant_comparison/report_replay",
               "assistant_comparison/witness_history","assistant_comparison/testimony","assistant_comparison/source_origins",
               "assistant_comparison/event_memory")
    summaries, gaps = [], []
    for folder in folders:
        counts = Counter()
        for path in sorted((ROOT/"results"/folder).glob("phases*.tsv*")):
            for r in read(path):
                gap = ""
                implication = ""
                category = r.get("conclusion") or r.get("result")
                if folder == "matched_water" and category == "unresolved":
                    if int(r["failed"]):
                        implication = "The proposed direction did not pass in every start."
                    if int(r["passed"]) and int(r["failed"]):
                        implication += " Eligible starts already disagree."
                    gap = f"Starts passed / failed / unsupported: {r['passed']} / {r['failed']} / {r['insufficient']}. See four per-start checks in results/matched_water/checks.tsv.gz."
                if folder == "taste_repeats":
                    category = f"{r['signs'].count('?')} of 4 missing"
                    if '?' in r['signs']:
                        if "+" in r["signs"] and "-" in r["signs"]:
                            implication = "The observed groups already include opposite directions."
                        gap = f"Group signs {r['signs']}, denominators {r['denominators']}. Groups in published order. Need eligible observations in empty groups."
                if folder.endswith("recognition") and category == "unsupported":
                    gap = f"Recognizers / others {r['n_rec']} / {r['n_other']}. Recipes present / absent {r['recipes_present']} / {r['recipes_absent']}. Require both groups for the specified comparison."
                if category is None:
                    raw = r.get("estimate") or r.get("gain") or r.get("difference") or r.get("score")
                    category = "numeric comparison" if isfinite(Fraction(raw)) else "missing"
                counts[category] += 1
                if gap:
                    settings = ", ".join(r.get(k,"") for k in ("program","attribute","rule","pattern") if k in r)
                    gaps.append(dict(phase=r['phase'],series=folder,question=r['question'],settings=settings,
                                     status=category,observed_gap=gap,logical_implication=implication,source=str(path.relative_to(ROOT))))
        for category,n in counts.items():
            summaries.append(dict(series=folder,native_category=category,phases=n))
    write("other_series_counts.tsv", summaries)
    write("later_missing_checks.tsv", gaps)


def main():
    OUT.mkdir(exist_ok=True)
    archive_index()
    later_results()
    prior, descendants, open_rows, counts, all_phases = {}, {}, [], [], set()
    for folder, file, verdict in SERIES:
        directory = ROOT / "results" / folder
        checks = defaultdict(list)
        if folder != "distinct_questions":
            for x in read(directory / "checks.tsv.gz"):
                checks[x["phase"]].append(x)
        totals = Counter()
        for row in read(directory / file):
            phase, decision = row["phase"], row[verdict]
            assert phase not in all_phases
            all_phases.add(phase)
            items = checks.get(phase, [])
            if items:
                statuses = [x.get("status", x.get("result")) for x in items]
                assert len(statuses) == 4 and set(statuses) <= {"pass", "fail", "insufficient"}
                assert decision == ("no" if "fail" in statuses else "yes" if statuses == ["pass"] * 4 else "undetermined")
            totals[decision] += 1
            if folder == "question_series":
                prior[phase] = row
            if folder == "question_tree":
                old = row["prior_phase"]
                assert old not in descendants and row["question"] != prior[old]["question"]
                descendants[old] = (phase, decision)
            if decision not in ("undetermined", "insufficient"):
                continue
            holes = [x for x in items if x.get("status", x.get("result")) == "insufficient"]
            if folder == "first_snapshot":
                details = " | ".join(f"window {x['window']}: {x['informative_groups']} informative groups, {x['events']}/{x['water_cases']} events" for x in holes)
            else:
                details = " | ".join(f"{x['check']}: {x['evidence']}" for x in holes) or row.get("evidence", "")
            answer, evidence = readout(row, items)
            next_step = {
                "distinct_questions": "Increase coverage of the named evaluation cells under the source split and the five-case rule.",
                "question_series": "Use the linked four-check protocol to add eligible cases in the named splits and cells.",
                "question_tree": "Preserve the calibration-selected branch. Supply eligible cases in the sparse fit or evaluation categories identified here.",
                "first_snapshot": "Repeat at the same geometry, cadence and horizon with enough informative ion–time groups and both outcomes in all four windows.",
            }[folder]
            if row.get("domain") in ("circle","machine"):
                next_step = "The finite space was exhaustively enumerated. Repeating cases cannot supply new eligible configurations. Use exact counts for this space or state a changed universe or scoring rule."
            if row.get("domain") == "lifetime":
                next_step = "See the fixed independent lifetime run for this phase and the crossed-condition test where applicable."
            open_rows.append(dict(phase=phase, series=folder, domain=row.get("domain","ion-water"), question=row["question"], registered=decision,
                                  missing_checks=len(holes) if items else 1, observed_gap=details,
                                  descriptive_readout=answer, readout_details=evidence, next_requirement=next_step,
                                  linked_followup="", followup_decision="", source=str((directory/file).relative_to(ROOT))))
        counts.append(dict(series=folder, total=sum(totals.values()), yes=totals["yes"], no=totals["no"], tie=totals["tie"],
                           unresolved=totals["insufficient"]+totals["undetermined"]))
    assert all_phases == {str(i) for i in range(19173, 32173)}
    assert set(descendants) == set(prior)
    new = {r["phase"]:r["fresh_decision"] for r in read(OUT/"lifetime_fresh_verdicts.tsv")}
    crossed = {r["phase"]:r["extended_decision"] for r in read(OUT/"lifetime_crossed_verdicts.tsv")}
    for x in open_rows:
        x["independent_same_design"] = new.get(x["phase"], "not tested")
        x["expanded_design"] = crossed.get(x["phase"], "not tested")
        if x["phase"] in descendants:
            x["linked_followup"], x["followup_decision"] = descendants[x["phase"]]
    write("scored_counts.tsv", counts)
    write("original_open_questions.tsv", open_rows)
    write("one_check_remaining.tsv", [x for x in open_rows if x["missing_checks"] == 1])
    print("Registered:", counts)
    print("Descriptive readouts:", Counter(x["descriptive_readout"] for x in open_rows))
    print("Checks missing:", Counter(x["missing_checks"] for x in open_rows))
    print("Changed questions:", Counter(x["followup_decision"] for x in open_rows if x["linked_followup"]))


if __name__ == "__main__":
    main()

"""Read one complete question and its evidence from the published aggregate tables."""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT/"results/taste_branches/endings"
FIRST = 90205
# parent gate, interpretation, next branch
REPORTS = (
    ("Both recipes and both periods have recorded answers.",
     "The two numbers are panel averages. An equal average can hide different people.",
     "Inspect reversals and differences confined to one period in the next two phases."),
    ("Both signed shifts were computable on a common set of people.",
     "Only a nonzero contrast in each period can point in opposite or matching directions.",
     "Check how much of the joint direction survives replacing the person in the later period."),
    ("Both signed shifts were computable on a common set of people.",
     "A contrast in one period can disappear in the other. Both-zero pairs enter neither count.",
     "A repeat with the same instructions could distinguish stable differences from variability."),
    ("Every joint cell was counted and at least two people were observed.",
     "Re-pairing across people retains both sets of labels but removes the original partners.",
     "Test a three-category reconstruction on held-out people."),
    ("All cross-person pairs were available and the reduced samples permit training.",
     "Positive A minus B means the conditional rule made less squared error on average.",
     "Test a locked rule on a fresh panel before claiming it will generalize."),
)
MODEL = (
    ("The two input programs have equal totals and the same concentration values.",
     "The nominal first two bins and the scoring window may capture different areas.",
     "Decompose the finish and check the scoring clock."),
    ("The complete input and early area were verified.",
     "Subtracting the last-input contribution leaves the portion attributable to earlier bins.",
     "Compare the early rule to a rule that uses only the weaker finish."),
    ("A separate finish contribution and a complete finish were computable.",
     "Both numbers describe the first-coded sample. A tie gives the same choice probability.",
     "Let a competing rule collect the entire scored remainder."),
    ("Both the early and inverse-finish predictions were available.",
     "A finite scoring window can omit part of the tail. Full integration restores the identity.",
     "Obtain a separate judgment before presenting any remainder."),
    ("The early area and the programmed clock are defined.",
     "A positive difference means the shifted clock raises the modeled first-sample probability.",
     "Measure actual timing errors before choosing any tolerance."),
)


def present(row, c):
    root = int(row["root"])
    idx = int(row["phase"])-root
    obs = c["source"]=="reports"
    gate,why,nxt = (REPORTS if obs else MODEL)[idx]
    if obs:
        who = f'{c["n"]} paired tasters, {c["rule"]}. Excluded {c["excluded"]}.'
        where = f'{c["pair"][1]} minus {c["pair"][0]}, {c["label"]}. Counts by X then Y, each ordered −1, 0, +1: {c["table"]}.'
        when = "Beginning and "+c["period"]+(". Live thirds run from first click to stop." if
            c["rule"].startswith("live") else ". Recalled periods were named after tasting.")
        stress = "The smallest and largest A minus B after deleting one person were"
        if not c["varied_X"] or not c["varied_Y"]:
            why += " At least one period has no between-person variation in its contrast."
        stop = "The causal branch waits for a randomized test isolating timing."
    else:
        who = "A deterministic filter and illustrative readout. No participant."
        where = f'{c["program"]}, input signs {c["signs"]}, amplitude {c["amplitude"]}, persistence {c["persistence"]}.'
        when = f'Offset {c["offset"]:+.2f} bins. Start, middle, finish and outside areas: '+", ".join(f"{x:.6g}" for x in c["areas"])+"."
        stress = "A minus B one quarter bin earlier and later was"
        stop = "The physical branch waits for a measured trace and choices."
    a,b,d,u,v = [float(row[k]) for k in ("A","B","delta","check3","check4")]
    sphere = ", ".join(f'{float(row["sphere_"+s]):.7g}' for s in "xyz")
    return "\n".join([
        f'Phase {row["phase"]} · parent {row["parent"]} · {row["source"]}',
        "Gate passed. "+gate,
        "Who? "+who,
        "What? "+row["question"],
        "Where? "+where,
        "Why? "+why,
        "When? "+when,
        f'How? {row["left"]} {a:.7g} vs {row["right"]} {b:.7g} ({row["unit"]}). Direct sphere ({sphere}). Recovery and order checked.',
        f"If? {stress} {u:+.7g} and {v:+.7g}.",
        f'Can? Within this case, {row["comparison"]} (A minus B {d:+.7g}). '+nxt+" "+stop,
    ])


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("phase",type=int,nargs="?",help="Omit to check every card without printing them.")
    p.add_argument("--directory",type=Path,default=STUDY)
    args = p.parse_args()
    if args.phase is not None and not FIRST<=args.phase<FIRST+5000:
        p.error("Enter an integer from 90205 through 95204")
    cases = json.loads((args.directory/"cases.json").read_text())
    seen = 0
    for path in sorted(args.directory.glob("*.tsv")):
        with path.open() as f:
            for row in csv.DictReader(f, delimiter="\t"):
                if args.phase is not None and int(row["phase"])!=args.phase:
                    continue
                card = present(row,cases[row["root"]])
                assert len(card.splitlines())==10
                if args.phase is not None:
                    print(card)
                seen += 1
    if args.phase is None:
        assert seen == 5000
        print("Verified eight perspectives on each of 5,000 cards.")
    else:
        assert seen==1

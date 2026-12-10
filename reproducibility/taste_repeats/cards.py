"""Build all eight perspectives from the measured result, or open one phase."""
import argparse
import csv
import gzip
from pathlib import Path

from analyze import NODES, save_gz

DEFAULT = Path(__file__).resolve().parents[2]/"results/taste_repeats"


def perspectives(row):
    node = NODES.index(row["node"])
    recipe, attribute, rule, pattern = [row[k] for k in ("program","attribute","rule","pattern")]
    method = "AEF-RATA" if rule.startswith("recalled") else "TDS" if rule == "live dominant" else "TCATA"
    support = row["denominators"]
    scores = [row[f"group{i}"] or "unavailable" for i in range(1,5)]
    timing = ("the participant’s own beginning, intermediate and finish judgments" if method=="AEF-RATA"
              else "thirds from the first click to STOP, each with a 20% occupancy threshold")
    why = [
        "A shifted panel rate could be produced by the order or by familiarity.",
        "People can agree by chance when almost everyone selects the same answer.",
        "A rare report yields high overall agreement if almost everyone omits it twice.",
        "Out-of-person prediction tests how well one known answer transfers to the second tasting.",
        "A person might select the descriptor on many recipes, independently of a specific repeat.",
    ][node]
    how = [
        "Subtract first from repeat selection frequency.",
        "Subtract agreement across all distinct-person pairings from same-person agreement.",
        "Divide the count positive twice by the count positive at least once, then subtract one half.",
        "Compare held-out squared error of the training panel rate with a forecast conditional on the first answer.",
        "Compare held-out squared error with and without the person's first answer, holding their three other first reports available to both models.",
    ][node]
    absent = [
        "A zero difference allows the same aggregate rate even if individuals switch.",
        "A zero gain means same-person matching adds no raw agreement over the specified comparison.",
        "An empty union leaves that group’s positive repeatability unmeasurable.",
        "A negative gain means the first-answer model increased held-out error.",
        "A negative gain means the specific repeat answer added error beyond the other-tasting baseline.",
    ][node]
    return {
        "Who":f"Which people count? {method} panel, four disjoint ID groups. Denominators are {support}.",
        "What":f"What is the outcome? {attribute}, {rule}, {pattern}. {row['question']}",
        "Where":f"Where is the comparison made? In both presentations of program {recipe}.",
        "Why":f"Why ask this question? {why}",
        "When":f"When is this pattern defined? In {timing}. The source placed the four duplicates at the end of the session.",
        "How":f"How was it scored? {how} Group scores are {', '.join(scores)}.",
        "If":f"If the comparison has limited evidence, how is that reflected? {absent}",
        "Can":f"Can the direction be seen across held-out groups? The signs are {row['signs']} in group order. These comparisons describe reporting under this recipe and rule.",
    }


def run(directory, phase):
    with gzip.open(directory/"phases.tsv.gz","rt") as f:
        rows = list(csv.DictReader(f,delimiter="\t"))
    if phase is None:
        save_gz(directory/"perspectives.tsv.gz",[dict(phase=r["phase"],**perspectives(r)) for r in rows])
        return
    if not 46198 <= phase <= 50197:
        raise ValueError("Phase must be between 46198 and 50197.")
    row=rows[phase-46198]
    print(f"Phase {phase} · {row['program']} · {row['attribute']} · {row['node']}\n")
    for label,answer in perspectives(row).items():
        print(f"{label} — {answer}")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("phase",type=int,nargs="?")
    p.add_argument("--directory",type=Path,default=DEFAULT)
    a=p.parse_args()
    run(a.directory,a.phase)

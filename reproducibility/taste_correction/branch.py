"""Render one complete question card, or audit every branch."""
import sys
from pathlib import Path
from run import Q, OUT, ROOT, PARENT, FAMILIES, STRESS, START, ORIGIN
import csv
import gzip

WHO=["Two modeled delivery lines", "A hypothetical choice rule", "A balanced set of planned presentations", "Independent hypothetical tasters with correlated repeats"]
WHEN=["Within the six-bin capture, split at bin three",
      "After both samples, with both presentation orders weighted equally",
      "After a planned binary judgment can be lost",
      "At the end of a fixed set of valid repeated judgments"]
PRE=["Separate line captures can differ despite equal programmed totals.",
     "The mirror design admits an inverse-finish explanation.",
     "Incomplete choices can affect inference.",
     "Person-level choice is the proposed outcome."]
GATES=[
 ["Both window totals exist.","The two start areas are defined.","The same-start control is computable.","The line assignments can be exchanged."],
 ["The mirror choice probability is defined.","The mirror choice probability is defined.","Each matched-finish probability exists.","The finish preference is computable."],
 ["Both orders have retained choices.","The observed wins and attempted count are available.","A lower completion has been constructed.","Retained fractions exist in each order."],
 ["Both the null threshold and power exist.","Repeated-trial power is defined.","Directional tails can be separated.","One-trial and repeated power are defined."]]
WHY=[
 ["Equal program sums allow unequal finite captures if the tail is delayed.",
  "Lag and line gain can attenuate or exaggerate the start difference.",
  "Future input cannot explain a difference before it arrives in this causal filter.",
  "The earlier input can persist into a nominally equal finish.",
  "Reversing the lines tests whether the sign depends on the apparatus."],
 ["The mirror pair compares a difference of two weights.",
  "Holding the finish fixed removes a pure finish preference.",
  "Holding the start fixed exposes sensitivity to later information.",
  "Averaging over finishes can conceal opposing effects.",
  "The concordant pair compares a sum of weights where the mirror compares a difference."],
 ["Loss related to the choice can bias the retained fraction.",
  "Equal order weights do not restore missing outcomes within orders.",
  "Assigning every missing response to LH is the lower extreme.",
  "Assigning every missing response to HL is the upper extreme.",
  "Equal counts by order can still conceal selective loss."],
 ["The same cutoff must control false positives under the assumed null.",
  "Treating correlated repeats as independent can relax the cutoff.",
  "A second answer from one person may add less information than a new person.",
  "A two-sided rejection can occur opposite to the alternative.",
  "The reference is a planning convention. Real power depends on unmeasured inputs."]]
WAIT=["Measure both outlet traces, mass, lag and carryover in the laboratory.",
      "Obtain randomized judgments with verified exposures.",
      "Audit actual reasons and timing for every omitted answer.",
      "Estimate heterogeneity and calibrate the planned analysis on separate pilot records."]


def card(rows,f,i):
    row=rows[i]
    k=PARENT[f][i]
    if k<0:
        gate=f'Phase {ORIGIN[f]} supplies the design question. '+PRE[f]
    else:
        parent=rows[k]
        gate=(f'Phase {parent["phase"]} asked: {parent["question"]} '
              f'Answer A={float(parent["A"]):.6g}, B={float(parent["B"]):.6g}. '+GATES[f][i-1])
    nxt=[rows[j]["question"] for j,node in enumerate(PARENT[f]) if node==i]
    a,b,d,lo,hi=[float(row[x]) for x in ("A","B","difference","check3","check4")]
    result="equal at reporting tolerance" if d==0 else ("A is larger" if d>0 else "B is larger")
    return "\n".join([
      "Phase "+row["phase"]+" · calculation only",
      "Parent and gate · "+gate,
      "Who? "+WHO[f]+".",
      "What? "+row["question"],
      "Where? "+FAMILIES[f]+", "+row["unit"]+" units. Settings "+row["setting"]+".",
      "Why? "+WHY[f][i],
      "When? "+WHEN[f]+".",
      f'How? A ({row["A_label"]}) {a:.7g}, B ({row["B_label"]}) {b:.7g}. Direct spherical DNE inversion checked against arithmetic.',
      f'If? A minus B becomes {lo:+.7g} and {hi:+.7g} at {STRESS[f]}.',
      f'Can? Within this model {result} ({d:+.7g}). '+("Open: "+" ".join(nxt) if nxt else "Stop at the modeled comparison."),
      "Human interpretation waits. "+WAIT[f]])


if __name__=="__main__":
    data=ROOT/OUT
    n=0
    for f,name in enumerate(FAMILIES):
        with gzip.open(data/(name+".tsv.gz"),"rt") as stream:
            rows=list(csv.DictReader(stream,delimiter="\t"))
        for base in range(0,2500,5):
            group=rows[base:base+5]
            for i,row in enumerate(group):
                if len(sys.argv)>1 and int(row["phase"])!=int(sys.argv[1]):
                    continue
                text=card(group,f,i)
                assert all("\n"+x+"? " in text for x in ["Who","What","Where","Why","When","How","If","Can"])
                assert all(float(row[z])==float(row[z]) for z in ["A","B","check3","check4"])
                if len(sys.argv)>1:
                    print(text)
                n+=1
    if len(sys.argv)>1 and n!=1:
        sys.exit("Enter a phase from 95205 to 105204.")
    if len(sys.argv)==1:
        assert n==10000
        print("Checked 10,000 branch cards.")

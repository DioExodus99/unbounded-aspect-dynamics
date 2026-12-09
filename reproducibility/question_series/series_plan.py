"""Question-series catalog. Only clue patterns participate in rule selection."""
import csv
import gzip
import itertools
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(ROOT/"reproducibility/distinct_questions"))
from catalog import DOMAINS

SOURCE = ROOT/"results/distinct_questions/case_ledger.tsv.gz"
OPS = {"both":(0,0,0,1), "either":(0,1,1,1), "one":(0,1,1,0),
       "first_only":(0,0,1,0), "second_only":(0,1,0,0)}
METHODS = {
    "enrichment": ("Was the outcome more frequent under the rule across both splits, after matching other clues, and after any single case removal?",
                   ("cal_raw","eval_raw","eval_matched","eval_one_removal")),
    "compression": ("Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?",
                    ("cal_pattern_gap","eval_pattern_gap","eval_matched_gap","eval_one_label_flip")),
    "sphere": ("Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?",
               ("forward_brier","forward_log","reverse_brier","reverse_log")),
    "erasure": ("Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?",
                ("both_visible","first_erased","second_erased","worse_erasure")),
    "overlap": ("Could marginal counts determine the fraction of rule-positive outcome cases also showing the companion outcome to within a ten-point interval in both splits and at both resolutions?",
                ("cal_pooled","eval_pooled","cal_five_clues","eval_five_clues"))
}
FIELDS = ("phase","domain","target","a","b","rule","method","question")


def load_source():
    with gzip.open(SOURCE,"rt") as f:
        return list(csv.DictReader(f,delimiter="\t"))


def rule_name(op,a,b):
    return {"both":f"both [{a}] and [{b}]", "either":f"at least one of [{a}] and [{b}]",
            "one":f"exactly one of [{a}] and [{b}]", "first_only":f"[{a}] with [{b}] absent",
            "second_only":f"[{b}] with [{a}] absent"}[op]


def select_rules(patterns,limit):
    obs=sorted(set(patterns))
    seen={tuple(int(x[i]) for x in obs) for i in range(5)}
    rules=[]
    for op,table in OPS.items():
        for a,b in itertools.combinations(range(5),2):
            pairs=[2*int(x[a])+int(x[b]) for x in obs]
            if len(set(pairs))<4:
                continue
            v=tuple(table[i] for i in pairs)
            if v in seen or tuple(1-z for z in v) in seen:
                continue
            rules.append((a,b,op))
            seen.add(v)
            if len(rules)==limit:
                return rules
    raise ValueError("Insufficient distinct observable two-clue rules")


def tests(source):
    specs=[]
    for d,dom in DOMAINS.items():
        patterns={r["clues"] for r in source if r["domain"]==d}
        limit={"motor":20,"water":40}.get(d,30)
        for a,b,op in select_rules(patterns,limit):
            rule=rule_name(op,dom.clues[a],dom.clues[b])
            for target,outcome in enumerate(dom.targets):
                for method,(stem,_) in METHODS.items():
                    text=f"{dom.name}. Outcome: {outcome}. Rule: {rule}. {stem}"
                    if method=="overlap":
                        text += f" Companion outcome: {dom.targets[1-target]}."
                    specs.append(dict(phase=20173+len(specs),domain=d,target=target,a=a,b=b,
                                      rule=op,method=method,question=text))
    assert len(specs)==len({s["question"] for s in specs})==3000
    return specs


if __name__=="__main__":
    out=csv.DictWriter(sys.stdout,FIELDS,delimiter="\t",lineterminator="\n")
    out.writeheader()
    out.writerows(tests(load_source()))

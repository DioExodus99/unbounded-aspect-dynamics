"""The registered question tree. Runtime choices use calibration observations only."""
import csv
import gzip
import io
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"question_series"))
from series_plan import DOMAINS,OPS,rule_name

PREVIOUS=ROOT/"results/question_series/phases.tsv.gz"
LEDGER=ROOT/"results/distinct_questions/case_ledger.tsv.gz"
EXTERNAL=20473
SLOTS=("root","present","absent","present_followup","absent_followup")
PARENTS=(None,0,0,1,2)
SPECIAL=(
    "Does the two-snapshot high-occupancy rule still mark greater water replacement around sodium in the independently generated NavMs trajectory?",
    "When the high-occupancy rule holds, do sodium's two directional cones share more water identities than expected from full-shell persistence alone?",
    "When the high-occupancy rule is absent, do sodium's two directional cones share more water identities than expected from full-shell persistence alone?",
    "Within high-occupancy cases, does the earlier full-shell count improve sodium-to-potassium transfer of replacement forecasts under both geometries and losses?",
    "Outside high-occupancy cases, does the earlier full-shell count improve sodium-to-potassium transfer of replacement forecasts under both geometries and losses?")
GENERAL=(
    "Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?",
    "Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?",
    "Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?",
    "Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?",
    "Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?")
CHECKS=(("cal_cv_brier","eval_brier","eval_angular","worst_block_brier"),
        ("cal_direction","eval_direction","eval_matched","one_label_flip"),
        ("cal_direction","eval_direction","eval_matched","one_label_flip"),
        ("ordinary_brier","ordinary_log","sphere_brier","sphere_log"),
        ("ordinary_brier","ordinary_log","sphere_brier","sphere_log"))
SPECIAL_CHECKS=(("early_rate","late_rate","late_within_ion","worst_leave_ion"),
                ("early_excess","late_excess","late_ion_balanced","worst_late_block"),
                ("early_excess","late_excess","late_ion_balanced","worst_late_block"),*CHECKS[3:])
FIELDS=("phase","tree","slot","parent","prior_phase","prior_conclusion","domain","target","a","b","rule","question","checks")


def read(path):
    with (gzip.open(path,"rt") if path.suffix==".gz" else path.open()) as stream:
        return list(csv.DictReader(stream,delimiter="\t"))


def specs():
    upstream=read(PREVIOUS)
    assert len(upstream)==3000
    out=[]
    for offset in range(0,3000,5):
        prev=upstream[offset:offset+5]
        assert [x["method"] for x in prev]==["enrichment","compression","sphere","erasure","overlap"]
        first=23173+offset
        special=int(prev[0]["phase"])==EXTERNAL
        for k,p in enumerate(prev):
            d=DOMAINS[p["domain"]]
            y,a,b=(int(p[s]) for s in ("target","a","b"))
            stem=(SPECIAL if special else GENERAL)[k]
            rule=rule_name(p["rule"],d.clues[a],d.clues[b])
            question=stem if special else f"{d.name} · {d.targets[y]} · {rule}. {stem}"
            parent=first+PARENTS[k] if k else int(p["phase"])
            checks=(SPECIAL_CHECKS if special else CHECKS)[k]
            out.append(dict(phase=first+k,tree=first,slot=SLOTS[k],parent=parent,
                            prior_phase=int(p["phase"]),prior_conclusion=p["summary"],domain=p["domain"],
                            target=y,a=a,b=b,rule=p["rule"],question=question,checks=",".join(checks)))
    assert len({p["question"] for p in out})==3000
    return out


def table(rows,fields):
    stream=io.StringIO()
    w=csv.DictWriter(stream,fields,delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return stream.getvalue().encode()


def packed(path,content):
    with path.open("wb") as base,gzip.GzipFile(filename="",fileobj=base,mtime=0,mode="wb") as f:
        f.write(content)


if __name__=="__main__":
    packed(HERE/"registered.tsv.gz",table(specs(),FIELDS))

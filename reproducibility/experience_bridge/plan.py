"""Executable manifest for phases 26173 through 29172."""
import csv
import gzip
import io
from itertools import combinations
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
OUT=ROOT/"results/experience_bridge"
BLOCKS=("water P1","pungent P1","water P2","pungent P2","water P3","pungent P3","water P4","pungent P4")
MOLECULE=("earlier full shell ≥6","later full shell ≥6","earlier cone ≥2","later cone ≥2",
          "earlier cone contains ≥1/3 of full shell","later cone contains ≥1/3 of full shell")
EEG=("O1_early_slow","C3_early_slow","eye_early_slow","O1_late_slow","C3_late_slow","eye_late_slow")
WT=("at least one water replaced","at least one cone water retained","net gain in cone occupancy")
DT=("report with recalled content","impression without recalled content","report of no experience")
SLOTS=("root","support","alternative","support_followup","alternative_followup")
PARENTS=(None,0,0,1,2)
TASTE_STEMS=("Is the within-person rating contrast positive by four descriptive checks?",
 "Does the effect exceed 0.10 reported log units across participant groups and robust summaries?",
 "Are there meaningful within-person contrasts in both directions?",
 "Does a separate water recognition threshold improve prediction of whose contrast is positive?",
 "Can ratings from other people forecast the contrast better than predicting zero?")
PANEL_STEMS=("Is the outcome more frequent when both clues hold, including within observational units?",
 "Does the second clue improve outcome forecasts beyond the first clue?",
 "Does the first clue improve outcome forecasts beyond the second clue?",
 "Does the both-clues group have a higher outcome rate than each of the three other patterns?",
 "Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?")
BRIDGE_STEMS=("Do existing recordings identify whether local hydration exchange predicts this report at fixed dose?",
 "Do separate molecular and human event rates force the association to be positive in a hypothetical common population?",
 "Can opposing pairings produce the same two marginals while reversing the inferred relation?",
 "In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it?",
 "In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration?")
OLD={"bridge":23473,"dose":23473,"carrier_slope":23474,"carrier_level":23475,
     "carrier_difference":23476,"water":23473,"sleep":21373}
FIELDS=("phase","tree","parent","slot","domain","setting","a","b","target","description","question")


def make():
    groups=[]
    def add(domain,setting,a,b,target,desc):
        groups.append((domain,setting,a,b,target,desc))
    for level in (3,6):
        for ctx in (0,1):
            add("bridge",ctx,level,0,0,f"NaCl D{level}, {BLOCKS[ctx]}, a reported intensity above log(10), and sodium cone-water replacement")
    for block,name in enumerate(BLOCKS):
        for a,b in combinations(range(1,9),2):
            add("dose",block,a,b,0,f"{name}, higher D{b} minus lower D{a}")
    for setting in range(4):
        for a,b in combinations(range(1,9),2):
            add("carrier_slope",setting,a,b,0,f"P{setting+1} minus its water control in the D{b}–D{a} rating increase")
    for setting in range(4):
        for a in range(1,9):
            add("carrier_level",setting,a,0,0,f"P{setting+1} minus its water control at D{a}")
    for a,b in combinations(range(4),2):
        for k in range(1,9):
            add("carrier_difference",k,a,b,0,f"at D{k}, P{b+1}'s control-adjusted rating shift minus P{a+1}'s")
    for domain,settings,clues,outcomes in (("water",("Na","K"),MOLECULE,WT),("sleep",("oudiette","turku"),EEG,DT)):
        for setting in settings:
            for a,b in combinations(range(6),2):
                for y,outcome in enumerate(outcomes):
                    add(domain,setting,a,b,y,f"{setting}, {outcome}, using [{clues[a]}] and [{clues[b]}]")
    rows=[]
    for i,(domain,setting,a,b,y,desc) in enumerate(groups):
        root=26173+5*i
        stems=BRIDGE_STEMS if domain=="bridge" else PANEL_STEMS if domain in ("water","sleep") else TASTE_STEMS
        for j,stem in enumerate(stems):
            parent=OLD[domain] if j==0 else root+PARENTS[j]
            rows.append(dict(zip(FIELDS,(root+j,root,parent,SLOTS[j],domain,setting,a,b,y,desc,desc+". "+stem))))
    assert len(rows)==3000 and len(set(r["question"] for r in rows))==3000
    return rows


def tsv(rows):
    s=io.StringIO(); w=csv.DictWriter(s,fieldnames=rows[0],delimiter="\t",lineterminator="\n")
    w.writeheader();w.writerows(rows);return s.getvalue().encode()


def write(path,rows):
    data=tsv(rows)
    if path.suffix==".gz":
        with open(path,"wb") as f,gzip.GzipFile(filename="",fileobj=f,mode="wb",mtime=0) as z:z.write(data)
    else:path.write_bytes(data)


def read(path):
    with (gzip.open(path,"rt") if path.suffix==".gz" else path.open()) as f:return list(csv.DictReader(f,delimiter="\t"))


if __name__=="__main__":write(HERE/"registered.tsv.gz",make())

"""Independent standard-library checks. Add --sources for original-record score recounts."""
import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from io import TextIOWrapper
import json
import math
from pathlib import Path
from statistics import mean
from zipfile import ZipFile


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


def sphere_distance(p,q):
    den=math.sqrt((1+sum(x*x for x in p))*(1+sum(y*y for y in q)))
    return math.degrees(2*math.asin(min(1,math.dist(p,q)/den)))


def close(x,y,tol=1e-8):
    assert abs(float(x)-float(y))<tol,(x,y)


def sources_check(d,source):
    # An independent CSV reader uses the published source case IDs only locally.
    offset=1808
    truth={}
    for cohort,base in (("zhang","zhang.zip"),("oudiette","oudiette.zip")):
        with ZipFile(source/base) as z:
            member=next(n for n in z.namelist() if n.endswith("Records.csv") and "__MACOSX" not in n)
            with z.open(member) as f:
                raw=list(csv.DictReader(TextIOWrapper(f,encoding="utf-8-sig")))
        raw.sort(key=lambda r:sha256(("UAD POV 1455 / "+r["Case ID"]).encode()).hexdigest())
        for rec in raw:
            try: outcome=float(rec["Experience"])
            except ValueError: outcome=math.nan
            truth[offset]=(cohort,rec["Subject ID"],float(rec["Last sleep stage"]),outcome)
            offset+=1
    assert offset==2362
    error=defaultdict(lambda:defaultdict(list))
    fc=rows(d/"sleep_forecasts.tsv")
    assert len(fc)==len({(r["phase"],r["training"],r["model"]) for r in fc})==3324
    for r in fc:
        cohort,person,stage,observed=truth[int(r["phase"])]
        assert cohort==r["cohort"]
        if not math.isfinite(observed): continue
        a,b=float(r["any_probability"]),float(r["detail_probability"])
        assert 0<=b<=a+1e-10 and a<=1+1e-10
        goal=(float(observed>0),float(observed==2))
        scores=((a-goal[0])**2,(b-goal[1])**2,sphere_distance((a,b),goal))
        for sub in (["all","N2"] if stage==2 else ["all"]):
            error[cohort,r["training"],sub,r["model"]][person].append(scores)
    for r in rows(d/"sleep_scores.tsv"):
        e=error[r["cohort"],r["training"],r["subset"],r["model"]]
        assert len(e)==int(r["people"]) and sum(map(len,e.values()))==int(r["n"])
        byperson=[list(map(mean,zip(*episodes))) for episodes in e.values()]
        a,b,dist=map(mean,zip(*byperson))
        for actual,k in ((a,"any_brier"),(b,"detail_brier"),((a+b)/2,"brier"),(dist,"mean_sphere_deg")):
            close(actual,r[k])

    with ZipFile(source/"DATA _Phenomenological_control.zip") as z:
        with z.open("Rubber hand illusion_all_groups.csv") as f:
            group=list(csv.DictReader(TextIOWrapper(f,encoding="utf-8-sig"),skipinitialspace=True))
    eligible=[r for r in group if r["Instruction_Condition"].strip() in ("1","2","3","1.0","2.0","3.0")
              and r["Firstcondition"].strip() in ("S","A")]
    assert len(eligible)==353
    raw_diffs=Counter((int(float(r["S1.Synchronous"])-float(r["S1.Asynchronous"])),
                       int(float(r["S3.Synchronous"])-float(r["S3.Asychronous"]))) for r in eligible)
    saved=Counter((int(r["delta_touch"]),int(r["delta_owner"])) for r in rows(d/"ownership.tsv"))
    assert raw_diffs==saved


def check(root,source):
    d=root/"results/pov"
    m=rows(d/"phase_manifest.tsv")
    assert [int(r["phase"]) for r in m]==list(range(1455,2455))
    for r in m:
        path,anchor=r["report"].split("#")
        assert anchor=="phase-"+r["phase"] and ("\n## Phase "+r["phase"]+"\n") in (root/path).read_text()
    assert [len(rows(d/(name+".tsv"))) for name in ("ownership","awakenings","attention","spatial")]==[353,554,64,24]
    for r in rows(d/"awakenings.tsv"):
        p=[float(r["joint_any"]),float(r["joint_detail"])]
        q=[float(r["external_any"]),float(r["external_detail"])]
        close(sphere_distance(p,q),r["model_separation_deg"])
        close(p[0]-p[1],r["forecast_gap"])
    for r in rows(d/"attention.tsv"):
        # Rebuild the denominator from numbers of neutral/selected tokens.
        w=int(r["window"]); a=int(r["lag_A"]); b=int(r["lag_B"])
        strength=float(r["strength"])*(1 if r["cue"]=="A" else -1)
        va=w==0 or a<w; vb=w==0 or b<w
        ea=math.exp(strength) if va else 0
        eb=math.exp(strength if r["key_relation"]=="identical" else -strength) if vb else 0
        den=(w or 6)-int(va)-int(vb)+1+ea+eb
        close(ea/den,r["sensitivity_A"]);close(eb/den,r["sensitivity_B"]);close(0,r["future"])
    for r in rows(d/"spatial.tsv"):
        assert r["assistant"]==r["key"]==r["full_transform"]
    code=json.loads((d/"code_summary.json").read_text())
    assert code["spatial"]["recorded"]["always_A"]["joint"]==13
    assert code["spatial"]["recorded"]["north_default"]["joint"]==4
    if source: sources_check(d,source)
    print("Verified all 1,000 numbered records and 64 attention interventions."+
          (" Recounted ownership changes and all 24 EEG score rows from source records." if source else ""))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path,nargs="?",default=Path(__file__).resolve().parents[2])
    p.add_argument("--sources",type=Path)
    args=p.parse_args()
    check(args.root,args.sources)

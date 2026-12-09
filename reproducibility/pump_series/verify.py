"""Independent table checks: labels, exposure, per-phase identities, losses and paired coordinates."""
import argparse
import csv
import gzip
from math import acos, isclose, sqrt
from pathlib import Path
from statistics import mean
from shared import ROOT, workbook


def read(handle):
    return list(csv.DictReader(handle,delimiter="\t"))


def close(x,y,atol=2e-8):
    assert isclose(float(x),float(y),rel_tol=0,abs_tol=atol),(x,y)


def verify(out,source):
    def table(name):
        with (out/(name+".tsv")).open() as f: return read(f)
    early,bins,tracks,structures=[table(n) for n in ("early","bins","tracks","structures")]
    all_rows=early+bins+tracks+structures
    assert list(map(lambda r:int(r["phase"]),all_rows))==list(range(10059,13059))
    with gzip.open(out/"seven_questions.tsv.gz","rt") as f:
        qs=read(f)
    assert len(qs)==3000
    for i,q in enumerate(qs):
        assert q["phase"]==all_rows[i]["phase"] and all(q[k].endswith("?") and q[k+"_answer"] for k in
                                                        ("who","what","where","why","when","how","if"))
    wb=workbook(source)
    labels={"binding":{}, "dissociation":{}}
    for r in list(wb["Fig.5"].values)[2:]:
        labels[{"Event II":"binding","Event V":"dissociation"}[r[2]]][r[1]]=r[3]
    times=list(wb["Sup_Fig.2"].values)[2:]
    exposures={}
    for run in range(1,51):
        angles=[r[6+run] for r in times if r[6+run] is not None]
        bounds=[(-float("inf"),10),(10,20),(20,30),(30,40),(40,float("inf"))]
        exposures[run]=[sum(a<=x<b for x in angles) for a,b in bounds]
    assert sum(map(sum,exposures.values()))==22700
    for r in early:
        rid=int(r["run"]); group=labels[r["outcome"]]
        assert int(r["observed"])==int(rid in group) and int(r["fold"])==rid%5
        close(r["prevalence"],(sum(i%5!=rid%5 for i in group)+0.5)/41)
    for s in table("early_scores"):
        g=[r for r in early if r["prefix_ns"]==s["prefix_ns"] and r["outcome"]==s["outcome"]
           and (s["scope"]=="all" or r["followup_ns"]=="500")]
        assert len(g)==int(s["n"])
        for k in ("prevalence","standard","dne"):
            close(s[k],mean((float(r[k])-int(r["observed"]))**2 for r in g))
    angular={}
    for row in bins:
        run=int(row["run"]); j=int(row["bin"]); kind=row["outcome"]
        assert int(row["exposure_frames"])==exposures[run][j]
        d=labels[kind].get(run)
        assert row["observed_bin"]==(str(int(j==sum(d>=b for b in (10,20,30,40)))) if d is not None else "")
        angular.setdefault((run,kind),[]).append(row)
    for g in angular.values():
        assert len(g)==5
        for m in ("occupancy","density","arithmetic_mid","sphere_mid"):
            close(sum(float(r[m]) for r in g),1)
    for s in table("event_scores"):
        g=angular[(int(s["run"]),s["outcome"])]
        close(s["multiclass_brier"],sum((float(r[s["model"]])-int(r["observed_bin"]))**2 for r in g))
        positive=next(r for r in g if r["observed_bin"]=="1")
        close(s["sphere_error_rad"],acos(sqrt(float(positive[s["model"]]))))
    for r in tracks:
        t,end=int(r["time_ns"]),int(r["endpoint_ns"])
        assert int(r["run"])!=int(r["train_run"]) and int(r["at_risk"])==(t<end)
        assert r["event_within_50ns"]==(str(int(t<end<=t+50)) if t<end else "")
        if t>=end: assert all(r[m]=="" for m in ("elapsed","fraction","sphere","dne","prevalence"))
    for s in table("track_scores"):
        g=[r for r in tracks if r["run"]==s["run"] and r["ion"]==s["ion"] and r["at_risk"]=="1"]
        for m in ("elapsed","fraction","sphere","dne","prevalence"):
            close(s[m],mean((float(r[m])-int(r["event_within_50ns"]))**2 for r in g))
    assert len(set((r["pdb"],r["resid"],r["insertion"]) for r in structures))==1000
    for r in table("dark_controls"):
        if r["pdb"]=="6TK6":assert all(float(r[k])==0 for k in ("radial_rms_A","width_rms_A","sphere_angle_rad"))
    print("Verified 3000 unique cases, 21000 questions and answers, source event labels and exposure, numerical losses and reference controls.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=ROOT/"results"/"pump_series")
    p.add_argument("--workbook",type=Path)
    args=p.parse_args()
    verify(args.out,args.workbook)

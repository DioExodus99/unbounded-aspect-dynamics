"""Verify source events, selection, decoded geometry, Brier scores and current windows."""
import argparse
import csv
import gzip
import hashlib
import math
from collections import Counter
from itertools import groupby
from pathlib import Path

import numpy as np
from openpyxl import load_workbook

parser=argparse.ArgumentParser(description=__doc__)
for name in ("rotary","kr2","out"):
    parser.add_argument(name,type=Path)
args=parser.parse_args()


def table(name):
    with (args.out/(name+".tsv")).open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


for manifest in ("SHA256SUMS","DIAGNOSTIC_SHA256SUMS"):
    for line in (args.out/manifest).read_text().splitlines():
        digest,name=line.split("  ")
        assert hashlib.sha256((args.out/name).read_bytes()).hexdigest()==digest
phases=table("phases")
assert [int(r["phase"]) for r in phases]==list(range(17168,18168))
assert len({(r["run"],r["time_ns"]) for r in phases})==1000
with gzip.open(args.out/"questions.tsv.gz","rt") as f:
    qs=list(csv.DictReader(f,delimiter="\t"))
assert Counter((r["phase"],r["perspective"]) for r in qs)==Counter(
    (str(p),k) for p in range(17168,18168) for k in ("Who","What","Where","Why","When","How","If","Can"))

wb=load_workbook(args.rotary,read_only=True,data_only=True)
for run,sheet,col,quota in ((5,"Fig.3",6,285),(35,"Fig.4",10,580)):
    readings=[r for r in wb[sheet].iter_rows(min_row=4,values_only=True) if r[1] is not None]
    p=np.array([row[col] for row in readings])
    events={"loss":[],"return":[]}
    for zero,items in groupby(enumerate(p),key=lambda pair:pair[1]==0):
        block=list(items)
        if zero and len(block)>=3:
            events["loss"].append(block[0][0])
            if block[-1][0]+1<len(p):
                events["return"].append(block[-1][0]+1)
    eligible=range(5,len(p)-5)
    at_risk=[t for t in eligible if p[t]>0]
    chosen=sorted(at_risk,key=lambda t:hashlib.sha256(f"pump-state-v1/{run}/{t}".encode()).digest())[:quota]
    chosen+= [t for t in eligible if np.all(p[t-2:t+1]==0)]
    sub=[r for r in phases if int(r["run"])==run]
    assert sorted(chosen)==sorted(int(r["time_ns"]) for r in sub)
    for r in sub:
        t=int(r["time_ns"])
        which=r["endpoint"]
        limit=t+(3 if which=="loss" else 5)
        matches=[s for s in events[which] if t<s<=limit]
        assert int(r["y"])==bool(matches)
        assert r["first_future_event_ns"]==(str(min(matches)) if matches else "")
        x,y,z=[float(r["dne_"+j]) for j in "xyz"]
        assert abs(x*x+y*y+z*z-1)<1e-10
        assert abs(x/(1-z)-float(r["alpha_rad"]))<1e-9
        assert abs(y/(1-z)*36-float(r["delta_3ns_deg"]))<1e-8
        q=(readings[t][col-1]+.5)/(readings[t][col-1]+p[t]+1)
        assert abs(math.sin(float(r["alpha_rad"]))**2-q)<1e-10
    for row in table("scores"):
        if int(row["test_run"])!=run:
            continue
        sel=[r for r in sub if r["endpoint"]==row["endpoint"]]
        assert sum(int(r["y"]) for r in sel)==int(row["positive"])
        assert len({r["first_future_event_ns"] for r in sel if int(r["y"])})==int(row["distinct_future_events"])
        for m in ("frequency","ordinary_local","ordinary_full","sphere_local","sphere_full"):
            score=sum((float(r[m])-int(r["y"]))**2 for r in sel)/len(sel)
            assert abs(score-float(row[m]))<1e-10
        shifts=[float(r["shifted_brier"]) for r in table("timing_shifts") if r["endpoint"]==row["endpoint"] and int(r["test_run"])==run]
        assert len(shifts)==99 and sum(x<=float(row["sphere_full"]) for x in shifts)==int(row["shifts_as_good_or_better"])
wb.close()
wb=load_workbook(args.kr2,read_only=True,data_only=True)
source=list(wb["Figure1"].values)
for r in table("current_windows"):
    c=2 if int(r["intracellular_Na_mM"]) else 0
    a,b=map(float,(r["start_ms"],r["end_exclusive_ms"]))
    vals=[float(row[c+1]) for row in source[5:] if row[c] is not None and a<=float(row[c])<b]
    v=max(vals) if r["statistic"]=="maximum" else sum(vals)/len(vals)
    assert len(vals)==int(r["n_samples"]) and abs(v-float(r["current_pA"]))<1e-8
wb.close()
print("Verified 1,000 selected checkpoints, event times, geometry, 8,000 questions, timing comparisons and independent current windows.")

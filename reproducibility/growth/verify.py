"""Audit the published tables using independent formulae and workbook cells."""
import csv
import hashlib
import math
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import mean

import numpy as np
from openpyxl import load_workbook
from scipy.stats import binom

ROOT=Path(__file__).resolve().parents[2]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"results/growth"


def table(name):
    with (OUT/(name+".tsv")).open() as fp:
        return list(csv.DictReader(fp,delimiter="\t"))


def close(a,b,eps=1e-9):
    assert math.isclose(float(a),float(b),rel_tol=eps,abs_tol=eps),(a,b)


def angle_error(a,b):
    return abs((a-b+180)%360-180)


def raw_overlap(n,p,q):
    return sum(math.comb(n,k)*min(p**k*(1-p)**(n-k),q**k*(1-q)**(n-k)) for k in range(n+1))/2


def audit_files():
    for line in (OUT/"SHA256SUMS").read_text().splitlines():
        sha,path=line.split("  ",1)
        assert sha==hashlib.sha256((OUT/path).read_bytes()).hexdigest(),path
    phases=table("phase_manifest")
    assert [int(r["phase"]) for r in phases]==list(range(5555,7055))
    headings=Counter()
    for f in sorted((OUT/"phases").glob("*.md")):
        content=f.read_text()
        for phase,body in re.findall(r"## Phase (\d+)\n(.*?)(?=\n## Phase |\Z)",content,re.S):
            assert re.findall(r"^- (\w+)",body,re.M)==["Who","What","Where","Why","When","How","If"]
            headings[(phase,"phases/"+f.name)]+=1
    assert all(headings[(r["phase"],r["volume"])]==1 for r in phases)
    assert {r["phase"] for r in phases}=={r["phase"] for k in ["headings","origins","tracer","bounds","design"] for r in table(k)}
    if (ROOT/"PHASE_INDEX.md").exists():
        index=(ROOT/"PHASE_INDEX.md").read_text()
        assert all("results/growth/"+r["volume"]+"#phase-"+r["phase"] in index for r in phases)


def audit_headings():
    rows=table("headings")
    books={name:load_workbook(ROOT/"reproducibility/growth/sources"/name,data_only=True)
           for name in {r["workbook"] for r in rows}}
    for r in rows:
        obs=float(r["angle_deg"])
        close(books[r["workbook"]][r["sheet"]].cell(int(r["row"]),int(r["column"])).value,obs)
        train=[x for x in rows if x["phase"]!=r["phase"] and x["study"]==r["study"]
               and (r["study"]=="worm" or x["experiment"]!=r["experiment"])]
        same=[float(x["angle_deg"]) for x in train if x["group"]==r["group"]]
        others=[float(x["angle_deg"]) for x in train if x["group"]!=r["group"]]
        phi=[math.radians(a) for a in same]
        pred=math.degrees(math.atan2(sum(map(math.sin,phi)),sum(map(math.cos,phi))))
        close(angle_error(pred,obs),r["sphere_error"])
        close(angle_error(mean(same),obs),r["ordinary_error"])
        close(r["vector_error"],r["sphere_error"])
        sector=lambda a:math.floor((a+45)/90)%4
        p=[sum(sector(a)==i for a in same)/len(same) for i in range(4)]
        q=[sum(sector(a)==i for a in others)/len(others) for i in range(4)]
        weights=[(math.sqrt(v)+math.sqrt(w))**2 for v,w in zip(p,q)]
        for i in range(4):
            close((p[i]+q[i])/2,r[f"ordinary_p{i}"])
            close(weights[i]/sum(weights),r[f"sphere_p{i}"])
    rotations=table("origins")
    for group in {r["group"] for r in rotations}:
        series=[float(r["sphere_mae"]) for r in rotations if r["group"]==group]
        assert len(series)==24 and max(series)-min(series)<1e-8


def audit_tracer():
    rows=table("tracer")
    totals=Counter()
    for r in rows:
        n,t=int(r["depth"]),int(r["delay"])
        i=[0,.1,.35,1].index(float(r["rate"]))
        hist={int(a):int(b) for a,b in (v.split(":") for v in r["count_hist"].split(","))}
        assert sum(hist.values())==int(r["trials"])==128
        close(sum(k*v for k,v in hist.items())/128,r["mean_count"])
        for prefix,s in (("",float(r["sensitivity"])),("fixed_",.5)):
            initial=.05+.95*s
            ps=np.array([.05+.95*s*(1-rate)**t for rate in (0,.1,.35,1)])
            k=np.array(list(hist))
            q=k[:,None]/n
            x=np.sqrt(q*ps)+np.sqrt((1-q)*(1-ps))
            # Scalar expression for chord length under inverse stereographic projection.
            ds=abs(q-ps)/np.sqrt((1+q*q+initial**2)*(1+ps**2+initial**2))
            losses=(abs(q-ps),ds,-x,-binom.logpmf(k[:,None],n,ps))
            for name,loss in zip(("fraction","dne","root","likelihood"),losses):
                ties=abs(loss-loss.min(axis=1)[:,None])<1e-12
                credit=ties[:,i]/ties.sum(axis=1)
                close(sum(credit*np.array(list(hist.values())))/128,r[prefix+name])
        totals[(float(r["rate"]),r["movie_sha256"])]+=1
    assert sum(int(r["trials"]) for r in rows)==122880
    assert len(totals)==16 and len(set(totals.values()))==1
    for r in table("bounds"):
        e=raw_overlap(int(r["depth"]),float(r["p_persist"]),float(r["p_renew"]))
        close(e,r["exact_error"])
        assert float(r["sphere_lower"])-1e-11<=e<=float(r["sphere_upper"])+1e-11
    for r in table("design"):
        n=int(r["exact_depth"] or 513)
        p,q=float(r["p_persist"]),float(r["p_renew"])
        assert raw_overlap(n-1,p,q)>.10
        if n<=512:
            assert raw_overlap(n,p,q)<=.10
        cert=int(r["sphere_depth"] or 513)
        assert cert>=n


def audit_supplements():
    for r in table("regrowth"):
        N=int(r["inventory"])
        cap=min(N,64)
        for initial,pn,column in [(int(r["seed_size"]),0,"seeded"),(0,.01,"dispersed"),(0,0,"dispersed_no_nucleation")]:
            T=np.zeros((cap+1,cap+1))
            T[0,:2]=[1-pn,pn]
            for i in range(1,cap+1):
                if i==64:
                    T[i,i]=1
                    continue
                odds=float(r["strength"])*(N-i)/N
                T[i,i-1]=1/(1+odds)
                if i<N:
                    T[i,i+1]=odds/(1+odds)
            assert np.allclose(T.sum(axis=1),1)
            hit=np.linalg.matrix_power(T,512)[initial,64] if cap==64 else 0.
            close(hit,r[column])
    for r in table("cores"):
        exact=float(r["core_error"])
        assert float(r["core_lower"])<=exact<=float(r["core_upper"])
    for r in table("nested"):
        assert int(r["passive_group_mismatches"])==0
        close(float(r["p1"])-float(r["p0"]),r["signed_effect"])
        if float(r["receiver_error"])==.05:
            assert float(r["signed_effect"])>(.8 if r["model"]=="link" else -.04)
            if r["model"]=="shared":
                assert abs(float(r["signed_effect"]))<.04


if __name__=="__main__":
    audit_files()
    audit_headings()
    audit_tracer()
    audit_supplements()
    print("Verified 1,500 phase records, 10,500 questions, source cells, angle controls, tracer decisions, exact errors, nested controls and finite-inventory dynamics.")

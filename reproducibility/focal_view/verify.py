"""Check chemistry labels via a periodic tree, human outcomes against raw rows, and scoring."""
import csv
import gzip
import hashlib
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from ions import frames

source,repo,out=map(Path,sys.argv[1:])


def table(name):
    with (out/(name+".tsv")).open() as stream:
        return list(csv.DictReader(stream,delimiter="\t"))


for ln in (out/"SHA256SUMS").read_text().splitlines():
    digest,name=ln.split("  ")
    assert hashlib.sha256((out/name).read_bytes()).hexdigest()==digest
rows=table("phases")
assert [int(r["phase"]) for r in rows]==list(range(18168,19168))
with gzip.open(out/"questions.tsv.gz","rt") as stream:
    qa=list(csv.DictReader(stream,delimiter="\t"))
assert Counter((r["phase"],r["perspective"]) for r in qa)==Counter(
    (r["phase"],w) for r in rows for w in ("Who","What","Where","Why","When","How","If","Can"))

lookup={}
for f,(_,bounds,fields) in enumerate(frames(source)):
    L=bounds[:,1]-bounds[:,0]
    xyz=(np.column_stack([fields[k] for k in "xyz"])-bounds[:,0])%L
    c=fields["type"]==91
    na=fields["type"]==90
    tree=cKDTree(xyz[c],boxsize=L)
    ds,idx=tree.query(xyz[na],k=2)
    contacts=tree.query_ball_point(xyz[na],3.48)
    for a,d,ii,cc in zip(fields["id"][na],ds,idx,contacts,strict=True):
        lookup[f,int(a)]=(int(fields["id"][c][ii[0]]),set(fields["id"][c][cc].astype(int)),d[0],d[1]-d[0])
for r in rows[:500]:
    a,j,t=map(int,(r["who"],r["chloride"],r["index"]))
    near,cc,d,gap=lookup[t,a]
    assert near==j and not cc
    assert abs(float(r["distance"])-d)<1e-9 and abs(float(r["gap"])-gap)<1e-9
    prior=[lookup[k,a] for k in range(t-3,t)]
    assert int(r["prior_nearest"])==sum(n[0]==j for n in prior)
    assert int(r["prior_contacts"])==sum(j in n[1] for n in prior)
    ahead=lookup[t+1,a][1] | lookup[t+2,a][1]
    assert int(r["y"])==int(j in ahead) and int(r["any_contact"])==bool(ahead)
    x,y,z=(float(r["dne_"+n]) for n in "xyz")
    assert abs(x*x+y*y+z*z-1)<1e-9 and abs(x/(1-z)-float(r["angle"]))<1e-9

explicit={}
for source_row in table("public_inputs"):
    f=repo/source_row["path"]
    assert hashlib.sha256(f.read_bytes()).hexdigest()==source_row["sha256"]
    with f.open(encoding="utf-8-sig") as stream:
        groups={}
        for r in csv.DictReader(stream,delimiter="\t"):
            code=int(r["trial_type"])
            if code in {11,12,21,22,31,32}:
                groups.setdefault(int(r["trial_number"]),[]).append(r)
    for trial,group in groups.items():
        if len(group)==1 and float(group[0]["subjective_r"]) in (0,1):
            rr=group[0]
            explicit[int(source_row["who"]),trial]=(int(float(rr["subjective_r"])),int(rr["trial_type"]),float(rr["gabor_contrast"]))
for r in rows[500:]:
    k=(int(r["who"]),int(r["index"]))
    assert k[1]>200 and explicit[k][:2]==(int(r["y"]),int(r["code"]))
matches=table("matched_stimuli")
for rule in {r["rule"] for r in matches}:
    used=set()
    for r in (r for r in matches if r["rule"]==rule):
        a,b=((int(r["who"]),int(r[k])) for k in ("trial_a","trial_b"))
        assert a not in used and b not in used and a!=b
        used.update((a,b))
        ra,rb=explicit[a],explicit[b]
        assert ra[1]==rb[1] and ra[1]<30 and abs(ra[2]-rb[2])<=.0001
        assert int(r["differ"])==(ra[0]!=rb[0])
for row in table("scores"):
    if row["scope"]=="primary":
        sub=[r for r in rows if r["branch"]==row["branch"]]
        assert abs(float(row["brier"])-np.mean([(int(r["y"])-float(r[row["method"]]))**2 for r in sub]))<1e-10
print("Verified 1,000 phase identities and outcomes, all 8,000 perspective entries, matched reports, sphere inversion and primary scores.")

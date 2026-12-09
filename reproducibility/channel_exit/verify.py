"""Independently check numbered cases, identity-based exits, probability errors, and raw-atom examples."""
import argparse
import csv
import gzip
from collections import defaultdict
from itertools import combinations
from math import dist, isclose
from pathlib import Path
from statistics import mean

import numpy as np

from score import ROOT


def read(path):
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt") as h:return list(csv.DictReader(h,delimiter="\t"))


def audit(out):
    readings=read(out/"inputs"/"readings.tsv.gz");visits=read(out/"inputs"/"visits.tsv")
    phases=read(out/"phases.tsv");pred=read(out/"predictions.tsv");scores=read(out/"scores.tsv")
    assert [int(r["phase"]) for r in phases]==list(range(13059,14059))
    questions=read(out/"questions.tsv")
    assert [r["phase"] for r in questions]==[r["phase"] for r in phases]
    assert all(all("?" in r[k] for k in ("who","what","where","why","when","how","if_question")) for r in questions)
    inside=defaultdict(set)
    for v in visits:
        k=(v["species"],int(v["atom_1based"]))
        inside[k].update(range(int(v["first_inside"]),int(v["last_inside"])+1))
    groups=defaultdict(list)
    for r in readings:
        t=int(r["frame"]); key=(r["species"],int(r["atom_1based"]))
        group=inside[key];assert t in group
        delay=next((i for i in range(2,min(40,1023-t)+1) if t+i not in group and t+i-1 not in group),0)
        assert delay==int(r["exit_confirmation_delay"])
        groups[(key[0],t)].append((key[1],delay))
    assert sum(map(len,inside.values()))==len(readings)
    results=defaultdict(list)
    for r in pred:results[r["phase"],r["transfer"]].append(r)
    lookup={}
    for row in phases:
        n=int(row["phase"])-13059
        s=("Na","K")[n//500]; h=(10,40)[(n%500)//250]
        t=516+(n%250)*(983-516)//249; g=groups[s,t]
        assert (s,t,h)==(row["species"],int(row["frame"]),round(float(row["horizon_ns"])*20))
        positive={atom:int(0<delay<=h) for atom,delay in g}
        assert len(g)==int(row["eligible_ions"]) and sum(positive.values())==int(row["departures"])
        lookup[row["phase"]]=(s,h)
        for split in ("within","cross"):
            output=results[row["phase"],split]
            assert sorted(int(r["atom_1based"]) for r in output)==sorted(positive)
            for r in output:
                assert int(r["outcome"])==positive[int(r["atom_1based"])]
                assert (s==r["trained_on"])==(split=="within")
    for r in scores:
        s,h=r["species"],round(float(r["horizon_ns"])*20)
        rows=[v for v in pred if v["transfer"]==r["transfer"] and lookup[v["phase"]]==(s,h)]
        assert len(rows)==int(r["n_test"])
        if rows:
            model=r["model"]; grouped=defaultdict(list)
            for v in rows:
                prob=float(v[model]); assert 0<=prob<=1
                grouped[v["phase"]].append((prob-int(v["outcome"]))**2)
            assert isclose(mean(e for vs in grouped.values() for e in vs),float(r["brier"]),abs_tol=2e-8)
            assert isclose(mean(mean(vs) for vs in grouped.values()),float(r["equal_checkpoint_brier"]),abs_tol=2e-8)
    print("Verified 1000 cases, 7000 perspective entries, ion identities, future labels, probability errors and equal-checkpoint scores.")


def raw_checks(out,source):
    from mdtraj.formats import XTCTrajectoryFile
    rows=read(out/"inputs"/"readings.tsv.gz")
    index={(r["species"],int(r["frame"]),int(r["atom_1based"])):r for r in rows}
    for s in ("Na","K"):
        lines=(source/(s+".gro")).read_text().splitlines()[2:-1]
        names=[(l[5:10].strip(),l[10:15].strip(),int(l[:5])) for l in lines]
        ring=[i for i,(r,n,k) in enumerate(names) if (r,n,k)==("GLU","CA",178)]
        ions=[i for i,(r,n,_) in enumerate(names) if r==s.upper() and n==r]
        solvent=[i for i,(r,n,_) in enumerate(names) if (r,n)==("SOL","OW")]
        protein=[i for i,(r,n,_) in enumerate(names) if r not in ("SOL","POPC","NA","K","CL") and n[0]=="O"]
        with XTCTrajectoryFile(str(source/(s+".xtc")),"r") as handle:
            for frame in (0,4,193,470,516,733,983,1023):
                handle.seek(frame);arr,_,_,box=handle.read(1);coords=arr[0].astype(float);diagonal=box[0].diagonal()
                def wrap(delta):return (delta+diagonal/2)%diagonal-diagonal/2
                refs=wrap(coords[ring]-coords[ring[0]]);center=refs.mean(axis=0)+coords[ring[0]]
                found=set()
                for ion in ions:
                    displacement=wrap(coords[ion]-center);d=np.linalg.norm(displacement)
                    if d>1:continue
                    found.add(ion+1); row=index[s,frame,ion+1]
                    assert abs(float(row["r_nm"])-d)<2e-8
                    for group,prefix in ((solvent,"W"),(protein,"P")):
                        distances=np.linalg.norm(wrap(coords[group]-coords[ion]),axis=1)
                        for limit in (25,32):assert int(row[f"{prefix}{limit}"])==int(sum(distances<=limit/100))
                    local=wrap(coords[ring]-coords[ion])
                    widths=[(dist(local[i],local[j])+np.linalg.norm(local[i])+np.linalg.norm(local[j]))/2 for i,j in combinations(range(4),2)]
                    assert abs(float(row["width_nm"])-mean(widths))<2e-8
                assert found=={atom for sp,t,atom in index if (sp,t)==(s,frame)}
    print("Checked full-box oxygen counts, independent ring geometry and widths at 16 original trajectory frames.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=ROOT/"results"/"channel_exit")
    parser.add_argument("--raw",type=Path)
    a=parser.parse_args();audit(a.out)
    if a.raw:raw_checks(a.out,a.raw)

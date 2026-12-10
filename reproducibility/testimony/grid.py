"""Finite testimony models with exact integer event weights."""
import argparse
from collections import defaultdict
import csv
import gzip
import io
from itertools import product
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"taste_repeats"))
from analyze import sphere

DATA=HERE.parents[1]/"results/assistant_comparison/testimony"
FIRST=75205
VIEWS=("bare","stamp","credential","both")
RIVALS=("always_accept","keep_initial")
QUESTIONS=("Can the reader forecast an access-aware search more accurately than the rival's search",
           "When is agreement or disagreement between policies certain",
           "Which policy can be identified from the search plus the available record",
           "Granted one attendance-stamp or credential question, how much does search prediction improve",
           "Would following the best search prediction sacrifice accuracy about the actual location")
STRATA=("00","01","10","11")


def collect(p,a,f,view,rival):
    groups=[defaultdict(list) for _ in range(5)]
    for initial,flip,old,error,cred in product(range(2),repeat=5):
        weight=(p if flip else 10-p)*(a if old else 10-a)*(8-f if error else f)
        if not weight: continue
        actual=initial^flip
        claim=(initial if old else actual)^error
        aware=claim if cred and not old else initial
        alt=claim if rival=="always_accept" else initial
        record=(initial,claim)
        if view in ("stamp","both"): record+=(old,)
        if view in ("credential","both"): record+=(cred,)
        event=(weight,aware,alt,actual,old,cred)
        for g in (groups[0],groups[1+2*flip+error]): g[record].append(event)
    return groups


def values(group):
    if not group: return None
    totals=[0]*9
    for events in group.values():
        n=sum(e[0] for e in events)
        one,two,world=(sum(e[0]*e[j] for e in events) for j in (1,2,3))
        correct=max(one,n-one)
        diff=sum(e[0] for e in events if e[1]!=e[2])
        augmented=[]
        for flag in (4,5):
            count=0
            for v in (0,1):
                sub=[e for e in events if e[flag]==v]
                mass=sum(e[0] for e in sub)
                hit=sum(e[0]*e[1] for e in sub)
                count+=max(hit,mass-hit)
            augmented.append(count)
        same_guess=world if 2*one>n else n-world if 2*one<n else n/2
        add=(n,correct,max(two,n-two),n if diff==n else 0,n if diff==0 else 0,
             (max(one,two)+max(n-one,n-two))/2,max(augmented),max(world,n-world),same_guess)
        totals=[x+y for x,y in zip(totals,add)]
    n,aware,alt,dis,agree,ident,follow,world,guess=totals
    return [(aware/n,alt/n),(dis/n,agree/n),(ident/n,.5),(follow/n,aware/n),(world/n,guess/n)]


def score(node,ab):
    return sum(ab) if node==1 else ab[0]-ab[1]


def save():
    rows=[]
    primary=[]
    for p,a,f,view,rival in product((1,3,5,7,9),(1,3,5,7,9),range(4,9),VIEWS,RIVALS):
        calc=[values(g) for g in collect(p,a,f,view,rival)]
        root=FIRST+len(rows)
        for i,stem in enumerate(QUESTIONS):
            ab=calc[0][i]
            x,y,z=sphere(*ab)
            assert max(abs(x*x+y*y+z*z-1),abs(x/(1-z)-ab[0]),abs(y/(1-z)-ab[1]))<1e-12
            row=dict(phase=FIRST+len(rows),parent=root if i else "design",p=p/10,stale=a/10,
                     fidelity=f/8,view=view,rival=rival,node=i+1,
                     question=f"{stem} with {view} access against {rival}, switch {p/10:g}, stale {a/10:g}, fidelity {f/8:g}?",
                     first=ab[0],second=ab[1],score=score(i,ab),X=x,Y=y,Z=z)
            for label,g in zip(STRATA,calc[1:]):
                row["check_"+label]="" if g is None else score(i,g[i])
            rows.append(row)
            if (p,a,f)==(5,5,6):primary.append(row)
    assert len(rows)==len({r["question"] for r in rows})==5000
    for j in range(0,5000,250):
        buf=io.StringIO()
        out=csv.DictWriter(buf,fieldnames=rows[0],delimiter="\t",lineterminator="\n")
        out.writeheader()
        for r in rows[j:j+250]:
            out.writerow({k:format(v,".12g") if isinstance(v,float) else v for k,v in r.items()})
        (DATA/f"phases_{FIRST+j}_{FIRST+j+249}.tsv.gz").write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
    (DATA/"primary.json").write_text(json.dumps(primary,indent=2)+"\n")
    for r in primary:
        if r["rival"]=="always_accept" and r["view"] in ("bare","both"):
            print(r["phase"],r["view"],r["node"],r["first"],r["second"],r["score"])


def show(n):
    if not FIRST<=n<FIRST+5000: raise ValueError("Use 75205–80204")
    j=FIRST+(n-FIRST)//250*250
    with gzip.open(DATA/f"phases_{j}_{j+249}.tsv.gz","rt") as f:
        r=next(r for r in csv.DictReader(f,delimiter="\t") if int(r["phase"])==n)
    for k,v in r.items(): print(k,v or "no support")
    print("Who? The named listener. What? Their first search and the true location are distinct targets.")
    print("Where? The record grants",r["view"],"access. Why? Equally likely source policies can share an output.")
    print("When? A sender can repeat an old sighting. How? Exact enumeration of hidden histories.")
    print("If? The checks reveal movement and transmission errors. Can it identify felt experience? None of these labels measures that.")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--phase",type=int)
    a=ap.parse_args()
    if a.phase is None: save()
    else: show(a.phase)

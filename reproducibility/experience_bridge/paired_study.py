"""Analyze a future paired, same-trial hydration/report study or run the synthetic controls."""
import argparse
from collections import Counter,defaultdict
import csv
import json
import math
import numpy as np
from scipy.stats import t

REQUIRED=("person","trial","dose","carrier","nuisance","hydration_high","report_high")


def analyze(rows,permutations=999,seed=29173):
    ids=set();clean=[];missing=0
    for row in rows:
        if not all(k in row for k in REQUIRED):raise ValueError("Missing required columns")
        keys=tuple(str(row[k]).strip() for k in REQUIRED[:5])
        if not all(keys):raise ValueError("Missing trial ID, participant ID, condition, or nuisance stratum")
        pair=keys[:2]
        if pair in ids:raise ValueError("Duplicate trial within participant")
        ids.add(pair)
        values=[str(row[k]).strip() for k in REQUIRED[-2:]]
        if any(v not in ("","0","1") for v in values):raise ValueError("Binary measurements must be 0, 1 or blank")
        if "" in values:missing+=1;continue
        clean.append((keys[0],keys[2:],int(values[0]),int(values[1])))
    strata=defaultdict(list)
    for i,(p,s,x,y) in enumerate(clean):strata[p,s].append(i)
    report=dict(input_trials=len(ids),paired_trials=len(clean),missing_pairs=missing)
    useful=[np.array(g) for g in strata.values() if len({clean[i][2] for i in g})==2]
    people=sorted({clean[g[0]][0] for g in useful})
    report.update(informative_strata=len(useful),informative_people=len(people),informative_trials=sum(map(len,useful)))
    if len(people)<2:
        report["status"]="unidentified or insufficient for clustered inference"
        return report
    x=np.array([r[2] for r in clean]);y=np.array([r[3] for r in clean])
    units={p:j for j,p in enumerate(people)}
    num=np.zeros(len(people));den=np.zeros(len(people));parts=[]
    for g in useful:
        j=units[clean[g[0]][0]];xc=x[g]-x[g].mean();yg=y[g]
        num[j]+=xc@yg;den[j]+=xc@xc;parts.append((xc,yg))
    b=float(num.sum()/den.sum());n=len(people)
    se=math.sqrt(n/(n-1)*sum((num-b*den)**2))/sum(den);width=t.ppf(.975,n-1)*se
    rng=np.random.default_rng(seed);extreme=0
    for _ in range(permutations):
        sim=sum(cx@rng.permutation(gy) for cx,gy in parts)/den.sum()
        extreme+=int(abs(sim)>=abs(b)-1e-12)
    # Transfer to completely held-out participants. Only bins supported in training
    # enter both forecast scores; report the evaluation coverage explicitly.
    totals=Counter();hits=Counter();own=defaultdict(Counter);own_hits=defaultdict(Counter)
    for p,s,v,h in clean:
        for key in ((s,None),(s,v)):
            totals[key]+=1;hits[key]+=h;own[p][key]+=1;own_hits[p][key]+=h
    deltas=[]
    for p,s,v,h in clean:
        keys=[(s,None),(s,v)]
        ns=[totals[k]-own[p][k] for k in keys]
        if min(ns)<3:continue
        f=[(hits[k]-own_hits[p][k]+.5)/(nobs+1) for k,nobs in zip(keys,ns)]
        deltas.append((f[0]-h)**2-(f[1]-h)**2)
    dropped=[(num.sum()-a)/(den.sum()-d) for a,d in zip(num,den)]
    report.update(status="estimated",risk_difference=b,cluster_95=[float(b-width),float(b+width)],
                  within_stratum_permutation_p=(extreme+1)/(permutations+1),permutations=permutations,
                  leave_one_person_range=[float(min(dropped)),float(max(dropped))],
                  heldout_brier_gain=float(np.mean(deltas)) if deltas else None,heldout_scored=len(deltas))
    if b-width>0: decision="positive conditional association"
    elif b+width<0:decision="negative conditional association"
    else:decision="sign unresolved"
    report["conditional_result"]=decision
    report["interval_inside_plus_or_minus_10_points"]=bool(b-width>-.10 and b+width<.10)
    return report


def demo():
    output={}
    for beta in (0,.24):
        rng=np.random.default_rng(29175)
        rows=[]
        for p in range(32):
            for z,px in enumerate((.2,.8)):
                for j in range(16):
                    x=int(rng.random()<px)
                    y=int(rng.random()<.35+.30*z+beta*(x-px))
                    rows.append(dict(person=p,trial=16*z+j,dose="fixed",carrier="fixed",nuisance=z,
                                     hydration_high=x,report_high=y))
        output[f"synthetic_truth_{beta}"]=analyze(rows)
    output["missing_assay"]=analyze([{**r,"hydration_high":""} for r in rows])
    return output


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);a=p.add_mutually_exclusive_group(required=True)
    a.add_argument("--csv");a.add_argument("--demo",action="store_true")
    opt=p.parse_args()
    if opt.demo:r=demo()
    else:
        with open(opt.csv,newline="") as f:r=analyze(csv.DictReader(f))
    print(json.dumps(r,indent=2))

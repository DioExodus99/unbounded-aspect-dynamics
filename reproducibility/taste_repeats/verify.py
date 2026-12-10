"""Independently reconstruct binary reports and reevaluate the published check slots."""
import argparse
from collections import defaultdict
import csv
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
import openpyxl
from scipy.stats import t

from data import ATTR, PATTERNS, RECIPES, RULES, SHA256


def from_sheet(book):
    tables = {}
    start_stop = {}
    reference = defaultdict(dict)
    for norm, name in enumerate(("AEF-RATA","TDS","TCATA")):
        trials = defaultdict(list)
        for row in list(book[name].values)[1:]:
            if row[1] is not None:
                trials[(row[1],row[2])].append(row[3:6])
        ids = sorted({person for person,_ in trials})
        for (person,rec),events in trials.items():
            if rec in ("S04","S05") and norm==0:
                reference[person][rec]=int(any(per=="A" and attr=="Salty" and val is not None for per,attr,val in events))
        for rec in [n for s in RECIPES for n in (s,s+"_2")]:
            for a,label in enumerate(ATTR):
                for i,person in enumerate(ids):
                    events=trials[person,rec]
                    if norm == 0:
                        vals={per:(val or 0) for per,attr,val in events if attr==label}
                        for k in range(3):
                            key=(k,rec,a)
                            tables.setdefault(key,np.zeros((len(ids),3),int))[i]=[vals[per]>=k+1 for per in "AEF"]
                    else:
                        rule=norm+2
                        stop=next(float(time) for time,attr,_ in events if attr=="STOP")
                        assert stop>0
                        relevant=[(time,(attr==label if norm==1 else bool(val))) for time,attr,val in events
                                  if attr!="STOP" and (norm==1 or attr==label)]
                        duration=[0.,0.,0.]
                        for n,(lo,active) in enumerate(relevant):
                            if not active:
                                continue
                            hi=relevant[n+1][0] if n+1<len(relevant) else stop
                            for per in range(3):
                                duration[per]+=max(0,min(hi,(per+1)*stop/3)-max(lo,per*stop/3))
                        vals=[d>=stop/15-1e-11 for d in duration]
                        tables.setdefault((rule,rec,a),np.zeros((len(ids),3),int))[i]=vals
        start_stop[norm]=[(int(x.split("_")[-1])-1)%4 for x in ids]
    return tables,start_stop,reference


def pick(v,pattern):
    if pattern<3:
        return v[:,pattern]
    if pattern==3:
        return ((v[:,0]+v[:,1]==0)&(v[:,2]==1)).astype(int)
    return v[:,0]*v[:,2]


def independent(x,y,s,fold,k):
    use=fold==k
    a,b=x[use],y[use]
    matrix=a[:,None]==b[None,:]
    n=len(a)
    diagonal=np.diag(matrix).mean()
    null=matrix[~np.eye(n,dtype=bool)].mean()
    union=np.count_nonzero((a+b)>0)
    out=[np.mean(b-a),diagonal-null,(a*b).sum()/union-.5 if union else None]
    marginal=(1+y[~use].sum())/(2+np.sum(~use))
    for model in (4,5):
        improvements=[]
        for i in np.flatnonzero(use):
            train=(~use)&(s==s[i]) if model==5 else ~use
            base=(4*marginal+y[train].sum())/(4+np.sum(train)) if model==5 else marginal
            local=train&(x==x[i])
            aug=(4*base+y[local].sum())/(4+np.sum(local))
            improvements.append((y[i]-base)**2-(y[i]-aug)**2)
        out.append(np.mean(improvements))
    return out


def audit(workbook, results):
    assert hashlib.sha256(workbook.read_bytes()).hexdigest()==SHA256
    book=openpyxl.load_workbook(workbook,read_only=True,data_only=True)
    tabs,groups,reference=from_sheet(book)
    physical=defaultdict(dict)
    for s,tick,attr,value in list(book["Stimuli"].values)[1:]:
        if s and s.startswith("S") and s[1].isdigit() and attr in ATTR[:5]:
            physical[s][(tick,attr)]=value
    base=[s for s in physical if "_" not in s]
    for s in RECIPES:
        assert physical[s]==physical[s+"_2"]
    assert len(base)==14
    comparable=[]
    for i,u in enumerate(base):
        for v in base[i+1:]:
            if all(physical[u][t,tag]==physical[v][t,tag] for t in range(1,11) for tag in ATTR[:5]):
                comparable.append((u,v))
    assert not comparable
    book.close()
    with gzip.open(results/"phases.tsv.gz","rt") as f:rows=list(csv.DictReader(f,delimiter="\t"))
    with gzip.open(results/"perspectives.tsv.gz","rt") as f:pers=list(csv.DictReader(f,delimiter="\t"))
    with gzip.open(results/"trees.tsv.gz","rt") as f:trees=list(csv.DictReader(f,delimiter="\t"))
    assert len(rows)==len(pers)==4000 and len(trees)==800
    browser=[]
    for path in sorted((results/"browse").glob("*.tsv")):
        with path.open() as f:browser+=list(csv.DictReader(f,delimiter="\t"))
    assert browser==rows
    identity=[(r["program"],r["attribute"],r["rule"],r["pattern"],r["node"]) for r in rows]
    assert len(set(identity))==4000
    total=0
    for first in range(0,len(rows),5):
        r=rows[first]
        j,h,rule,p=RECIPES.index(r['program']),ATTR.index(r['attribute']),RULES.index(r['rule']),PATTERNS.index(r['pattern'])
        code=RECIPES[j]
        x=pick(tabs[rule,code,h],p)
        y=pick(tabs[rule,code+"_2",h],p)
        style=sum(pick(tabs[rule,other,h],p) for other in RECIPES if other!=code)
        folds=np.array(groups[0 if rule<3 else rule-2])
        detail=json.loads(trees[first//5]['fold_data'])
        for k in range(4):
            vs=independent(x,y,style,folds,k)
            d=detail[k]
            xyz=np.array(d["DNE"])
            assert np.allclose(xyz[:2]/(1-xyz[2]),[x[folds==k].mean(),y[folds==k].mean()])
            for node,val in enumerate(vs):
                record=rows[first+node]
                given=record[f"group{k+1}"]
                assert int(record["phase"])==46198+first+node
                assert int(record["parent"])==[46197,46198+first,46198+first,46199+first,46200+first][node]
                assert all(pers[first+node][key] for key in ("Who","What","Where","Why","When","How","If","Can"))
                denoms=list(map(int,record["denominators"].split(",")))
                expected_n=int(np.maximum(x[folds==k],y[folds==k]).sum()) if node==2 else int(sum(folds==k))
                assert denoms[k]==expected_n
                expected_sign="?" if val is None else "+" if val>1e-12 else "-" if val< -1e-12 else "0"
                assert record["signs"][k]==expected_sign
                if val is None:
                    assert given==""
                else:
                    np.testing.assert_allclose(float(given),val,atol=1e-11)
                    total+=1
    summary=json.loads((results/"summary.json").read_text())
    assert summary["supported_checks"]==total
    early,finish=[np.stack([tabs[0,r,0][:,per] for s in RECIPES for r in (s,s+"_2")]).mean(axis=0) for per in (0,2)]
    negative=np.array([np.mean(list(reference[person].values())) for person in sorted(reference)])
    for values,k in ((finish-early,'finish_minus_begin'),(early-negative,'early_late_salt_minus_no_salt')):
        low,high=t.interval(.95,len(values)-1,loc=values.mean(),scale=values.std(ddof=1)/np.sqrt(len(values)))
        np.testing.assert_allclose([low,high],summary[k]["ci"],atol=1e-12)
    assert int((early*8).sum())==summary["first_n"] and int((finish*8).sum())==summary["finish_n"]
    # Refit after each participant deletion using the direct per-person forecast function.
    folds=np.array(groups[0])
    forecast=[]
    for omit in [-1]+list(range(len(folds))):
        keep=np.arange(len(folds))!=omit
        by_recipe=[]
        for rec in RECIPES:
            x=tabs[0,rec,0][keep,2]
            y=tabs[0,rec+"_2",0][keep,2]
            style=sum(tabs[0,r,0][keep,2] for r in RECIPES if r!=rec)
            by_recipe.append(np.array([independent(x,y,style,folds[keep],k)[3:] for k in range(4)]))
        fold_means=np.mean(by_recipe,axis=0)
        if omit==-1:
            for j in range(2): np.testing.assert_allclose(fold_means[:,j],summary[f"brier_{j+4}"]["folds"],atol=1e-12)
        forecast.append(np.average(fold_means,axis=0,weights=np.bincount(folds[keep])))
    all_data,leave_one=forecast[0],np.asarray(forecast[1:])
    radius=t.ppf(.975,len(folds)-1)*(len(folds)-1)/np.sqrt(len(folds))*np.std(leave_one,axis=0,ddof=1)
    for j in range(2):
        np.testing.assert_allclose([all_data[j]-radius[j],all_data[j]+radius[j]],summary[f"brier_{j+4}"]["ci"],atol=1e-12)
    print(f"Verified 4,000 phases, {total:,} supported checks, all 800 sphere records across four groups, and source-level primary contrasts.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("workbook",type=Path)
    p.add_argument("results",type=Path)
    a=p.parse_args()
    audit(a.workbook,a.results)

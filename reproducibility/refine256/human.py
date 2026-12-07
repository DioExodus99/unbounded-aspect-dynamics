"""Study-separated selection and evaluation of three probability-pooling rules."""
import argparse
import csv
from hashlib import sha256
from io import TextIOWrapper
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[2]
GEOMETRIES=("flat","stereo","mass")
GRID=np.linspace(0,1,65)
STUDIES=("zhang","oudiette")
HASHES=("00b17e29bd1776a4b77fa978b018a21969b3ad588fd76b0a15998126ef90b64c",
        "238450b2ad7653d6b82ab2b30ae0f3a150dde75ec4fbbded93b5fee99e58a0e6")


def rates(p):
    return np.column_stack((p[:,1]+p[:,2],p[:,2]))


def masses(r):
    return np.column_stack((1-r[:,0],r[:,0]-r[:,1],r[:,1]))


def project(p):
    """Euclidean projection onto the closed probability simplex, by row."""
    s=np.sort(p,axis=1)[:,::-1]
    tau=(np.cumsum(s,axis=1)-1)/np.arange(1,4)
    dims=np.sum(s>tau,axis=1)
    return np.maximum(p-tau[np.arange(len(p)),dims-1,None],0)


def lift(r):
    rr=(r*r).sum(axis=1)[:,None]
    return np.column_stack((2*r,rr-1))/(1+rr)


def pool(p,q,t,kind):
    if kind=="flat":
        return (1-t)*p+t*q,0
    a,b=(lift(rates(v)) if kind=="stereo" else np.sqrt(v) for v in (p,q))
    chord=(1-t)*a+t*b
    m=chord/np.linalg.norm(chord,axis=1,keepdims=True)
    if kind=="mass": return m*m,0
    if kind!="stereo": raise ValueError(kind)
    raw=masses(m[:,:2]/(1-m[:,2,None]))
    outside=np.any(raw < -1e-12,axis=1)
    out=project(raw)
    # Preserve any exact common simplex face at floating-point precision.
    out[abs(out)<2e-15]=0
    return out/out.sum(axis=1,keepdims=True),int(outside.sum())


def original(source):
    frame=[]
    for study,digest in zip(STUDIES,HASHES):
        path=source/(study+".zip")
        h=sha256()
        with path.open("rb") as f:
            for part in iter(lambda:f.read(2**20),b""):h.update(part)
        if h.hexdigest()!=digest:raise ValueError("Source archive mismatch: "+study)
        with ZipFile(path) as z:
            member=next(x for x in z.namelist() if x.endswith("Records.csv") and "__MACOSX" not in x)
            with z.open(member) as f:
                rows=list(csv.DictReader(TextIOWrapper(f,encoding="utf-8-sig")))
        rows.sort(key=lambda r:sha256(("UAD POV 1455 / "+r["Case ID"]).encode()).hexdigest())
        for r in rows:
            try: obs=float(r["Experience"])
            except ValueError: obs=np.nan
            frame.append(dict(prior_phase=1808+len(frame),phase=2455+len(frame),study=study,
                              person=r["Subject ID"],outcome=obs))
    return pd.DataFrame(frame)


def losses(p,y):
    observed=np.eye(3)[y]
    prob=p[np.arange(len(y)),y]
    with np.errstate(divide="ignore"):
        log=-np.log(prob)
    return np.column_stack((((p-observed)**2).sum(axis=1),((rates(p)-rates(observed))**2).mean(axis=1),
                            log,-np.log(.99*prob+.01/3)))


def input_pairs(f,ids,training):
    result=[]
    for name in ("baseline","joint"):
        x=f[(f.training==training)&(f.model==name)].set_index("phase").loc[ids,["any_probability","detail_probability"]]
        values=masses(x.to_numpy())
        assert values.min()>=-1e-10
        result.append(np.maximum(0,values)/np.maximum(0,values).sum(axis=1,keepdims=True))
    return result


def weights(ids):
    _,idx,counts=np.unique(ids,return_counts=True,return_inverse=True)
    return 1/counts[idx]


def average(y,w):
    return np.average(y,axis=0,weights=w)


def run(source,out):
    meta=original(source)
    case_labels = meta[["phase", "study", "prior_phase", "outcome"]].copy()
    case_labels["outcome"] = case_labels["outcome"].astype("Int64")
    case_labels.to_csv(out/"human_outcomes.tsv", sep="\t", index=False, na_rep="NA")
    f=pd.read_csv(ROOT/"results/pov/sleep_forecasts.tsv",sep="\t")
    records=[];scores=[];tuning=[];contrasts=[]
    for study in STUDIES:
        tr=meta[(meta.study!=study)&meta.outcome.notna()]
        te=meta[meta.study==study]
        p,q=input_pairs(f,tr.prior_phase,"held_person")
        first,second=input_pairs(f,te.prior_phase,"other_study")
        w=weights(tr.person);y=tr.outcome.to_numpy(dtype=int)
        valid=te.outcome.notna().to_numpy()
        dest_y=te[valid].outcome.to_numpy(dtype=int)
        dest_ids=te[valid].person.to_numpy()
        dest_w=weights(dest_ids)
        predictions={"simple":(first,0,0.),"joint":(second,0,1.)}
        for geom in GEOMETRIES:
            errors=[]
            for t in GRID:
                prediction,_=pool(p,q,t,geom)
                error=float(average(losses(prediction,y)[:,0],w))
                errors.append(error)
                tuning.append(dict(source=tr.study.iloc[0],target=study,geometry=geom,weight=t,brier=error))
            near=[i for i,x in enumerate(errors) if x<=min(errors)+1e-13]
            t=GRID[min(near,key=lambda i:(abs(GRID[i]-.5),GRID[i]))]
            for suffix,u in (("half",.5),("fit",t)):
                guess,repairs=pool(first,second,u,geom)
                predictions[geom+"_"+suffix]=(guess,repairs,u)
        per_person={}
        for model,(guess,repairs,t) in predictions.items():
            assert np.allclose(guess.sum(axis=1),1) and guess.min()>=0
            l=losses(guess[valid],dest_y)
            values=average(l,dest_w)
            per_person[model]=pd.Series(l[:,0]).groupby(dest_ids).mean().to_numpy()
            scores.append(dict(target=study,source=tr.study.iloc[0],model=model,weight=t,n=int(valid.sum()),
                         people=len(set(dest_ids)),category_brier=values[0],paired_brier=values[1],raw_log=values[2],
                         smoothed_log=values[3],impossible=int(np.isinf(l[:,2]).sum()),projection_repairs=repairs))
            for i,(ph,prob) in enumerate(zip(te.phase,guess)):
                records.append(dict(phase=ph,target=study,model=model,weight=t,scored=int(valid[i]),
                               negative=prob[0],without_detail=prob[1],detail=prob[2]))
        for suffix in ("half","fit"):
            for geom in ("mass","stereo"):
                d=per_person[geom+"_"+suffix]-per_person["flat_"+suffix]
                rng=np.random.default_rng(24553454)
                lo,hi=np.quantile(rng.choice(d,(10000,len(d)),replace=True).mean(axis=1),[.025,.975])
                contrasts.append(dict(target=study,comparison=geom+"_"+suffix,count=len(d),minus_flat=d.mean(),lo=lo,hi=hi))
    for name,data in (("human_predictions",records),("human_scores",scores),("source_tuning",tuning),("human_contrasts",contrasts)):
        pd.DataFrame(data).to_csv(out/(name+".tsv"),sep="\t",index=False,float_format="%.15g")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("source",type=Path);p.add_argument("out",type=Path)
    args=p.parse_args();run(args.source,args.out)

"""Compare fixed geometry rules with participant-held-out and cohort-held-out evaluation."""
import argparse
from pathlib import Path
from itertools import product

import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist

from prepare import LENGTHS, OUT, write_gzip

TARGETS = ("turku", "oudiette")
REGIMES = ("transfer", "within")
WEIGHTS = ("person", "episode")
VIEWS = ("early", "late", "mean", "unsigned", "signed")
ENDS = ("any", "content", "impression_if_no_content", "content_if_affirmative", "three_class")
MODELS = ("frequency", "stage_eye", "ordinary", "sphere")


def squared(x):
    return cdist(x, x, metric="sqeuclidean")


def distances(frame, view, geometry):
    pieces = []
    for site in ("C3", "O1"):
        windows = []
        for when in ("early","late"):
            pair = frame[[f"{site}_{when}_slow", f"{site}_{when}_alpha"]].to_numpy()
            triple = np.column_stack((pair, 1-pair.sum(axis=1)))
            assert triple.min() >= -1e-9
            windows.append(np.sqrt(triple.clip(0)) if geometry == "sphere" else triple)
        early, late = windows
        if view in ("early","late"):
            pieces.append(early if view == "early" else late)
        else:
            pieces.append((early+late)/2)
            if view in ("signed","unsigned"):
                delta = late-early
                pieces.append(delta if view=="signed" else np.abs(delta))
    return squared(np.column_stack(pieces))


def scaled_block(d, train, test):
    distribution = d[np.ix_(train,train)]
    positive = distribution[distribution > 0]
    shape = (len(test),len(train))
    if not len(positive):
        return np.zeros(shape)
    return d[np.ix_(test,train)] / np.median(positive)


def splits(meta, target, regime):
    in_target = meta.study.to_numpy()==target
    if regime == "transfer":
        yield np.flatnonzero(~in_target),np.flatnonzero(in_target)
    else:
        person = meta.person.to_numpy()
        for who in np.unique(person[in_target]):
            yield np.flatnonzero(in_target & (person!=who)),np.flatnonzero(in_target & (person==who))


def weight(person, kind):
    if kind=="episode":
        return np.ones(len(person))
    _, groups, counts = np.unique(person,return_inverse=True,return_counts=True)
    return len(person)/(len(counts)*counts[groups])


def forecast(kernel, weighted_labels, prior):
    mass = kernel @ weighted_labels
    return (mass + prior) / (mass.sum(axis=1,keepdims=True)+1)


def model_grid(meta, target, regime, eye, scalp):
    y = np.eye(3)[meta.report.to_numpy(dtype=int)]
    person,stage = meta.person.to_numpy(),meta.stage.to_numpy()
    target_ix = np.flatnonzero(meta.study==target)
    result = np.full((len(WEIGHTS),len(meta),len(MODELS),3), np.nan)
    seen = np.zeros(len(meta), int)
    for train,test in splits(meta,target,regime):
        assert not len(np.intersect1d(train,test))
        if regime=="within":
            assert not set(person[train]) & set(person[test])
        seen[test]+=1
        base = (stage[test,None] != stage[train]).astype(float) + scaled_block(eye,train,test)
        kernels = [np.exp(-0.5*base)]
        for d in scalp:
            kernels.append(np.exp(-0.5*(base+scaled_block(d,train,test))))
        for k,kind in enumerate(WEIGHTS):
            weighted = y[train] * weight(person[train],kind)[:,None]
            prior = (weighted.sum(axis=0)+0.5)/(weighted.sum()+1.5)
            result[k,test,0] = prior
            for i,kernel in enumerate(kernels,1):
                result[k,test,i] = forecast(kernel,weighted,prior)
    assert (seen[target_ix]==1).all() and seen.sum()==len(target_ix)
    result = result[:,target_ix]
    np.testing.assert_allclose(result.sum(axis=-1),1,atol=1e-12)
    assert (result>0).all()
    return result


def losses(p, y, endpoint):
    keep = np.ones(len(y),bool)
    if endpoint=="three_class":
        return keep, ((p-np.eye(3)[y][:,None,:])**2).sum(axis=-1)
    if endpoint=="any":
        pred, truth = p[:,:,1:].sum(axis=2), y>0
    elif endpoint=="content":
        pred, truth = p[:,:,2], y==2
    elif endpoint=="impression_if_no_content":
        keep = y!=2
        pred,truth = p[:,:,1]/(p[:,:,0]+p[:,:,1]),y==1
    else:
        assert endpoint=="content_if_affirmative"
        keep = y!=0
        pred,truth = p[:,:,2]/(p[:,:,1]+p[:,:,2]),y==2
    return keep,(pred[keep]-truth[keep,None])**2


def mean_person(a,people):
    return np.array([a[people==i].mean(axis=0) for i in np.unique(people)])


def intervals(x):
    rng=np.random.default_rng(1415915158)
    indices=rng.integers(len(x),size=(5000,len(x)))
    return np.quantile(x[indices].mean(axis=1),[.025,.975],axis=0)


def as_point(any_rate, content_rate):
    v=np.array([any_rate,content_rate])
    s=float(v@v)
    return np.r_[2*v,s-1]/(1+s)


def primary_diagnostics(target,regime,meta,p,phase):
    y=meta.report.to_numpy(int)
    people=meta.person.to_numpy()
    known=y==2
    any_p=p[:,:,1:].sum(axis=2)
    a,b=any_p[:,3],any_p[:,2]
    diff_zero=a*a-b*b
    diff_one=(1-a)**2-(1-b)**2
    low=np.where(known,diff_one,np.minimum(diff_zero,diff_one))
    high=np.where(known,diff_one,np.maximum(diff_zero,diff_one))
    true=np.where(y>0,diff_one,diff_zero)
    lo,observed,hi=mean_person(np.column_stack((low,true,high)),people).mean(axis=0)
    assert lo-1e-12<=observed<=hi+1e-12
    obs=mean_person(np.column_stack((y>0,y==2)),people).mean(axis=0)
    raw=as_point(*obs)
    rows=[]
    for index,model in enumerate(MODELS):
        predicted=mean_person(np.column_stack((any_p[:,index],p[:,index,2])),people).mean(axis=0)
        point=as_point(*predicted)
        np.testing.assert_allclose(point[:2]/(1-point[2]),predicted,atol=1e-12)
        np.testing.assert_allclose(np.linalg.norm(point),1,atol=1e-12)
        gap=predicted[0]-predicted[1]
        assert abs(gap-mean_person(p[:,index,1],people).mean())<1e-12
        angle=np.degrees(np.arctan2(np.linalg.norm(np.cross(point,raw)),point@raw))
        rows.append(dict(target=target,regime=regime,phase_any=phase, model=model,
                         observed_any=obs[0],observed_content=obs[1],predicted_any=predicted[0],
                         predicted_content=predicted[1],predicted_impression=gap,
                         sphere_x=point[0],sphere_y=point[1],sphere_z=point[2],angle_deg=angle))
    return dict(target=target,regime=regime,phase_any=phase,hidden=int((~known).sum()),
                lower=lo,revealed=observed,upper=hi), rows


def score(out, source):
    frame=pd.read_csv(source/"features.tsv.gz",sep="\t")
    inventory=pd.read_csv(source/"inventory.tsv",sep="\t")
    valid=inventory.loc[inventory.all_windows_finite & inventory.report.isin([0,1,2]),["study","episode"]]
    frame=frame.merge(valid,on=["study","episode"],validate="many_to_one")
    rows, ledgers, masks, charts = [], [], [], []
    ids={v:i for i,v in enumerate(product(TARGETS,REGIMES,WEIGHTS,LENGTHS,VIEWS,ENDS),14159)}
    for length in LENGTHS:
        meta=frame[frame.length==length].sort_values(["study","episode"]).reset_index(drop=True)
        eye=squared(np.column_stack([(meta[f"eye_early_{b}"]+meta[f"eye_late_{b}"])/2 for b in ("slow","alpha")]))
        for view in VIEWS:
            scalp=[distances(meta,view,g) for g in ("ordinary","sphere")]
            for target,regime in product(TARGETS,REGIMES):
                data=meta[meta.study==target]
                y=data.report.to_numpy(dtype=int)
                people=data.person.to_numpy()
                forecasts=model_grid(meta,target,regime,eye,scalp)
                for kind,p in zip(WEIGHTS,forecasts):
                    config=dict(target=target,regime=regime,training_weight=kind,window_seconds=length,view=view)
                    first=ids[target,regime,kind,length,view,"any"]
                    ledger=data[["episode","person","report"]].copy()
                    ledger.insert(0,"first_phase",first)
                    ledger.insert(0,"regime",regime)
                    ledger.insert(0,"target",target)
                    for i,name in enumerate(MODELS):
                        for c in range(3):
                            ledger[f"{name}_{c}"]=p[:,i,c]
                    ledgers.append(ledger)
                    primary=kind=="person" and length==12 and view=="signed"
                    for end in ENDS:
                        use,loss=losses(p,y,end)
                        if not use.any():
                            raise ValueError(f"No observations: {target} {end}")
                        by=mean_person(loss,people[use])
                        metrics=dict(zip(MODELS,by.mean(axis=0)))
                        row=dict(phase=ids[target,regime,kind,length,view,end],**config,
                                 endpoint=end,episodes=int(use.sum()),people=len(by),
                                 **{n+"_brier":v for n,v in metrics.items()},
                                 sphere_minus_ordinary=metrics["sphere"]-metrics["ordinary"],
                                 sphere_minus_stage_eye=metrics["sphere"]-metrics["stage_eye"],
                                 ordinary_minus_stage_eye=metrics["ordinary"]-metrics["stage_eye"])
                        if primary:
                            for (i,j),tag in zip(((3,2),(3,1),(2,1)),("sphere_ordinary","sphere_stage_eye","ordinary_stage_eye")):
                                low,high=intervals(by[:,i]-by[:,j])
                                row[tag+"_low"],row[tag+"_high"]=low,high
                        rows.append(row)
                    if primary:
                        masked, chart = primary_diagnostics(target,regime,data,p,first)
                        masks.append(masked)
                        charts.extend(chart)
    out.mkdir(parents=True,exist_ok=True)
    scores=pd.DataFrame(rows).sort_values("phase")
    assert list(scores.phase)==list(range(14159,15159))
    scores.to_csv(out/"phases.tsv",sep="\t",index=False,float_format="%.10g",na_rep="NA")
    for (target,regime), ledger in pd.concat(ledgers).groupby(["target","regime"]):
        write_gzip(ledger.sort_values(["first_phase","episode"]),out/f"forecasts_{target}_{regime}.tsv.gz")
    for name,rows in (("mask_reveal",masks),("dne",charts)):
        pd.DataFrame(rows).to_csv(out/(name+".tsv"),sep="\t",index=False,float_format="%.10g")


if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--source",type=Path,default=OUT)
    a.add_argument("--out",type=Path,default=OUT)
    options=a.parse_args()
    score(options.out,options.source)

"""Standard probability coordinates and unit-sphere coordinates on matched observations."""
from math import acos, degrees

import numpy as np

import human


def histogram(values):
    return np.bincount(values,minlength=7)[1:]/len(values)


def distances(frames,sl):
    p,q=[histogram(f.sbjConfidence.iloc[sl]) for f in frames]
    return np.abs(p-q).sum()/2, np.linalg.norm(p-q)


def compare_people(blocks,pairs,source):
    data={}
    for name,key in (("social","S"),("observe","O")):
        data[name]=human.load_pairs(source,key),human.load_pairs(source,key+"-I")
    forecasts=[]
    for row in [*blocks,*pairs]:
        pair,isolated=[v[row["pair"]] for v in data[row["task"]]]
        step=row["trials"]
        start=(row.get("block",1)-1)*step
        sl=slice(start,start+step)
        tv,l2=distances(pair,sl)
        before_tv,before_l2=distances(isolated,sl)
        row.update(tv=tv,isolated_tv=before_tv,tv_delta=tv-before_tv,l2=l2,isolated_l2=before_l2,l2_delta=l2-before_l2)
        if start==0:
            continue
        p,q=[histogram(f.sbjConfidence.iloc[:start]) for f in pair]
        flat=(p+q)/2
        midpoint=np.sqrt(p)+np.sqrt(q)
        sphere=midpoint**2/(midpoint@midpoint)
        labels=np.concatenate([f.sbjConfidence.iloc[sl].to_numpy() for f in pair])
        outcomes=np.eye(6)[labels-1]
        scores=[float(np.mean(np.sum((outcomes-prob)**2,axis=1))) for prob in (flat,sphere)]
        row.update(flat_brier=scores[0],sphere_brier=scores[1],sphere_minus_flat=scores[1]-scores[0])
        forecasts.append(dict(phase=row["phase"],task=row["task"],pair=row["pair"],block=row["block"],
                              train_ratings=2*start,test_ratings=len(labels),flat_brier=scores[0],sphere_brier=scores[1],
                              sphere_minus_flat=scores[1]-scores[0],
                              **{f"{name}_{i}":v for name,vec in (("flat",flat),("sphere",sphere)) for i,v in enumerate(vec,1)}))
    # All block rows have the same TSV schema; first blocks have no prior training observations.
    for row in blocks:
        for k in ("flat_brier","sphere_brier","sphere_minus_flat"):
            row.setdefault(k,None)
    def sign(v):
        return 0 if abs(v)<1e-12 else (1 if v>0 else -1)
    summary={}
    for name in ("social","observe"):
        rows=[r for r in pairs if r["task"]==name]
        f=[r for r in forecasts if r["task"]==name]
        summary[name]={k:np.mean([r[k] for r in rows]) for k in ("tv","isolated_tv","tv_delta","l2","isolated_l2","l2_delta")}
        summary[name].update({k:np.mean([r[k] for r in f]) for k in ("flat_brier","sphere_brier","sphere_minus_flat")})
        summary[name].update(tv_angle_direction_differences=sum(sign(r["angle_delta"])!=sign(r["tv_delta"]) for r in rows),
                             l2_angle_direction_differences=sum(sign(r["angle_delta"])!=sign(r["l2_delta"]) for r in rows),
                             sphere_wins=sum(r["sphere_minus_flat"] < -1e-12 for r in f),
                             flat_wins=sum(r["sphere_minus_flat"] > 1e-12 for r in f),
                             ties=sum(abs(r["sphere_minus_flat"])<=1e-12 for r in f))
    return forecasts,summary


def compare_wiring(rows):
    agreement_matches=0
    influence_matches=0
    for r in rows:
        c=[r["n"+x] for x in ("00","01","10","11")]
        p=np.array(c).reshape(2,2)/sum(c)
        independent=p.sum(axis=1)[:,None]*p.sum(axis=0)[None,:]
        phi=degrees(acos(2*r["agreement"]-1))
        tv=float(np.abs(p-independent).sum()/2)
        agreement_matches+=int((phi<=60+1e-12)==(r["agreement"]>=.75))
        influence_matches+=int((max(r["ab_angle"],r["ba_angle"])>1e-12)==(max(r["effect_ab"],r["effect_ba"])>0))
        r.update(observed_angle_deg=phi,dependence_tv=tv)
    return dict(agreement_classifications_matching=agreement_matches,intervention_classifications_matching=influence_matches)

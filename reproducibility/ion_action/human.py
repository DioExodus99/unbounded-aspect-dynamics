"""Build anonymized inputs and compare order-sensitive sleep report models across studies."""
import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

STUDIES=("zhang","oudiette")
SITES=("O1","C3")
MODELS=("nuisance",)+tuple(g+"_"+m for g in ("flat","sphere") for m in ("late","mean","unsigned","signed"))
ROOT=Path(__file__).resolve().parents[2]


def save(frame,path):
    frame.to_csv(path,index=False,sep="\t",float_format="%.12g",na_rep="NA")


def prepare(source,out):
    if sha256(source.read_bytes()).hexdigest()!="66dd892dd45780edaeec9bd45a9a2ecba5627811b88f1c4859889747d9e05bab":
        raise ValueError("Historical EEG feature file differs from the frozen release")
    df=pd.read_csv(source)
    groups=[]
    for study in STUDIES:
        x=df[df.study==study].copy()
        # Preserve the public prior phase mapping, without publishing original case or person IDs.
        x["sort_key"]=x["case"].map(lambda case:sha256(("UAD POV 1455 / "+case).encode()).hexdigest())
        people=sorted(x.person.unique(),key=lambda i:sha256(f"UAD/ion_action/{study}/{i}".encode()).digest())
        x["group"]=x.person.map({old:i+1 for i,old in enumerate(people)})
        groups.append(x.sort_values("sort_key"))
    df=pd.concat(groups,ignore_index=True)
    df.insert(0,"phase",range(3955,4509))
    old=pd.read_csv(ROOT/"results/refine256/human_outcomes.tsv",sep="\t")
    assert np.array_equal(df.report,old.outcome,equal_nan=True) and list(df.study)==list(old.study)
    cols=["phase","study","group","stage","report"]+[k for k in df if k.startswith(("O1_","C3_","eye_"))]
    save(df[cols],out/"eeg_inputs.tsv")


def weight(groups):
    _,ids,counts=np.unique(groups,return_inverse=True,return_counts=True)
    w=1/counts[ids]
    return w*len(w)/sum(w)


def features(df,model,reverse=False):
    early,late=("late","early") if reverse else ("early","late")
    stage=df.stage.to_numpy()
    base=[(stage==n).astype(float) for n in range(6)]
    for band in ("slow","alpha"):
        base.append((df["eye_early_"+band]+df["eye_late_"+band]).to_numpy()/2)
    if model=="nuisance":
        return np.column_stack(base)
    geom,method=model.split("_")
    for site in SITES:
        def vector(w):
            a=df[[f"{site}_{w}_{b}" for b in ("slow","alpha")]].to_numpy()
            triple=np.column_stack((a,1-a.sum(axis=1)))
            assert np.isfinite(triple).all() and triple.min()>=0
            return np.sqrt(triple) if geom=="sphere" else triple
        e,l=vector(early),vector(late)
        base.extend((l if method=="late" else (e+l)/2).T)
        if method in ("unsigned","signed"):
            delta=l-e
            base.extend((abs(delta) if method=="unsigned" else delta).T)
    return np.column_stack(base)


def fit_predict(train,test,y,w):
    center=np.average(train,axis=0,weights=w)
    scale=np.sqrt(np.average((train-center)**2,axis=0,weights=w))
    scale[scale<1e-10]=1.
    clf=LogisticRegression(C=1,solver="lbfgs",tol=1e-10,max_iter=2000)
    clf.fit((train-center)/scale,y,sample_weight=w)
    return clf.predict_proba((test-center)/scale)[:,1]


def run(out):
    df=pd.read_csv(out/"eeg_inputs.tsv",sep="\t")
    forecast=[];scores=[];contrasts=[]
    for target in STUDIES:
        train=df[df.study!=target].dropna(subset=["report"])
        test=df[df.study==target]
        valid=test.report.notna().to_numpy()
        wt=weight(train.group.to_numpy())
        group=test.group.to_numpy()[valid]
        for end in ("any","detail"):
            truth=lambda x:(x>0 if end=="any" else x==2).astype(int)
            ytrain=truth(train.report.to_numpy())
            y=truth(test.report.to_numpy()[valid])
            person_loss={}
            for model in MODELS:
                a,b=features(train,model),features(test,model)
                p=fit_predict(a,b,ytrain,wt)
                if model.endswith("_signed"):
                    switched=fit_predict(a,features(test,model,True),ytrain,wt)
                    both=fit_predict(features(train,model,True),features(test,model,True),ytrain,wt)
                    assert max(abs(both-p))<1e-8
                else:
                    switched=np.full(len(test),np.nan)
                errors=(p[valid]-y)**2
                pp=pd.Series(errors).groupby(group).mean().to_numpy()
                person_loss[model]=pp
                scores.append(dict(target=target,endpoint=end,model=model,n=len(y),people=len(pp),brier=pp.mean(),
                                   reverse_target_brier=np.average((switched[valid]-y)**2,weights=weight(group)) if model.endswith("_signed") else np.nan))
                for ph,val,rev in zip(test.phase,p,switched):
                    forecast.append(dict(phase=ph,target=target,endpoint=end,model=model,p=val,reversed_target_p=rev))
            comparisons=[(f"{g}_signed",f"{g}_{m}") for g in ("flat","sphere") for m in ("late","mean","unsigned")]
            comparisons.append(("sphere_signed","flat_signed"))
            for m0,m1 in comparisons:
                d=person_loss[m0]-person_loss[m1]
                b=np.random.default_rng(39555554).choice(d,(5000,len(d))).mean(axis=1)
                lo,hi=np.quantile(b,[.025,.975])
                contrasts.append(dict(target=target,endpoint=end,first=m0,second=m1,delta=d.mean(),lo=lo,hi=hi))
    for name,rows in (("forecasts",forecast),("scores",scores),("contrasts",contrasts)):
        save(pd.DataFrame(rows),out/(name+".tsv"))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    parser.add_argument("--prepare",type=Path)
    args=parser.parse_args()
    if args.prepare:
        prepare(args.prepare,args.out)
    run(args.out)

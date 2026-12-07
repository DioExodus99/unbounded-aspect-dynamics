"""One critical trial per person, using exclusions in Nartker et al.'s released R scripts."""
import math
from zipfile import ZipFile
import numpy as np
import pandas as pd
from scipy.stats import norm
from perspective_stats import checked


def rate(x):
    x=np.asarray(x,dtype=float)
    n=len(x)
    assert n and np.isin(x,[0,1]).all()
    p=x.mean(); z=norm.ppf(.975); den=1+z*z/n
    mid=(p+z*z/(2*n))/den
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return {"n":n,"estimate":float(p),"interval":[max(0.,mid-half),min(1.,mid+half)]}


def trials(root,e):
    path=checked(root,"Data Archive.zip","6be0a4449a999326607961a54409d789198a335552d668b3cce7e6dae6fb4542")
    with ZipFile(path) as z:
        def tab(k):
            with z.open(f"Data Archive/Experiment {e}/Analysis and collated data/{k}.csv") as f:
                a=pd.read_csv(f,keep_default_na=False,low_memory=False)
            a.columns=a.columns.str.strip()
            return a
        d,i=tab("data"),tab("info")
    key="subjectIDCum" if e==2 else "subjectID"
    bad=set(i.loc[i.prolificPID.duplicated(),key])
    if e<=3:
        resp="responseLongerArm" if e==1 else "response_longerArm"
        bad.update(d.loc[(d.trialNum<3)&d.longerArm.ne(d[resp]),key])
        bad.update(i.loc[pd.to_numeric(i.ishihara,errors="coerce").ne(42),key])
        if e in [2,3]:
            bad.update(i.loc[i.drop(columns="comments").eq("").any(axis=1),key])
        if e==3:bad.update(i.loc[i.withdraw.ne("no"),key])
    else:
        reported=pd.to_numeric(d.reported_bounces,errors="coerce")
        actual=pd.to_numeric(d.actual_bounces,errors="coerce")
        bad.update(d.loc[(d.trialNum<2)&(((reported-actual).abs()/actual*100).round(1)>50),key])
        bad.update(d.loc[d.eq("").any(axis=1),key])
        bad.update(i.loc[i.playback_issues.eq("yes"),key])
    d=d[(d.trialNum==(3 if e<=3 else 2))&~d[key].isin(bad)].copy()
    assert d[key].is_unique
    notice={1:"responseNoticeAnything",2:"response_yesNo",3:"response_yesNo"}.get(e,"response_IBnotice")
    d=d[d[notice].isin(["yes","no"])].copy()
    d["seen"]=d[notice].eq("yes")
    if e in [1,3]:d["present"]=True
    elif e==2:d["present"]=d.trialType.eq("IBstimulus_present")
    else:d["present"]=d.IBpresence.eq("present")
    if e<=3:
        a,b={1:("IBlocation","responseLeftRight"),2:("IBstimulus_color","response_AFC"),3:("IBstimulus","response_AFC")}[e]
        d["target"]=d[a];d["choice"]=d[b];d["correct"]=d[a].eq(d[b])
        if e==3:d["certainty"]=pd.to_numeric(d.confidence_yesNo)
    else:
        for f in ["color","shape","location"]:
            d[f]=d["IB"+f].eq(d["response_IB"+f])
        d=d.merge(i[[key,"questionOrder"]],on=key,validate="one_to_one")
    return d


def balanced(d,feature,correct):
    return float(d.groupby(feature)[correct].mean().mean())

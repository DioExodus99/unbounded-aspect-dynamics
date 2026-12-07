"""State, report and cross-laboratory comparisons for short EEG sequence features."""
from functools import lru_cache
import numpy as np
import pandas as pd
from action_models import compare, pair, state_cv
from perspective_stats import mean
from timing_waveforms import prep_sed, prep_dream


@lru_cache(maxsize=2)
def eeg(root, kind):
    path=root/("timing_"+kind+".csv")
    if not path.exists():
        (prep_sed if kind=="sed" else prep_dream)(root)
    d=pd.read_csv(path)
    return d.loc[d.usable==1].copy()


BASE=["s0","s1","s2","s3","s5","eye_perm","eye_rms"]


def dream(root):
    d=eeg(root,"dream").dropna(subset=["report"]).copy()
    d["y"]=d.report.eq(2).astype(int)
    for stage in [0,1,2,3,5]:
        d["s"+str(stage)]=d.stage.eq(stage).astype(float)
    return d


def report_diff(d,column,match=True):
    group=["person","stage"] if match else ["person"]
    cells=d.groupby([*group,"y"])[column].mean().unstack().dropna()
    diff=cells[1]-cells[0]
    return diff.groupby(level="person").mean() if match else diff


def scores(train,test,base,added=(),products=()):
    weights=1/train.groupby("person").person.transform("size")
    return compare(train,test,base,added,products,weight=weights)


def loo(d,base,added=(),products=()):
    rows=[]
    for person,test in d.groupby("person"):
        rows.append(scores(d[d.person!=person],test,base,added,products).mean())
    return pd.DataFrame(rows)


def transfer(d,base,added=(),products=()):
    result={}
    for a,b in [("zhang","oudiette"),("oudiette","zhang")]:
        train=d[d.study==a];test=d[(d.study==b)&d.stage.isin(train.stage.unique())]
        result[a+" to "+b]=scores(train,test,base,added,products).groupby(test.person).mean()
    return result

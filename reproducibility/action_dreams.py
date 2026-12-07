"""Matched stages and held-out prediction for original DREAM report categories."""
import numpy as np
import pandas as pd
from action_models import compare
from perspective_neural import signals

BASE=["stage0","stage1","stage2","stage3","stage5","eye_late_slow","eye_late_alpha"]
BANDS=["O1_late_alpha","Fp1_late_alpha"]
PRODUCT=[tuple(BANDS)]


def dreams(root):
    d=signals(root).dropna(subset=["detail"]).copy()
    d["y"]=d.detail.astype(int)
    for s in [0,1,2,3,5]:d["stage"+str(s)]=d.stage.eq(s).astype(int)
    d["back_change"]=d.O1_late_alpha-d.O1_early_alpha
    d["front_change"]=d.Fp1_late_alpha-d.Fp1_early_alpha
    return d


def evaluate(tr,te,base,added=(),products=()):
    w=1/tr.groupby("person").person.transform("size")
    return compare(tr,te,base,added,products,weight=w)


def within(d,base,added=(),products=()):
    rows=[]
    for who,te in d.groupby("person"):
        tr=d[d.person!=who]
        rows.append(evaluate(tr,te,base,added,products).mean())
    return pd.DataFrame(rows)


def across(d,base,added=(),products=()):
    results={}
    for a,b in [("zhang","oudiette"),("oudiette","zhang")]:
        tr=d[d.study==a];te=d[(d.study==b)&d.stage.isin(tr.stage.unique())]
        result=evaluate(tr,te,base,added,products).groupby(te.person).mean()
        results[a+" to "+b]=result
    return results

"""How much do people who never change their report contribute to prediction scores."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for name,g in d.groupby("study"):
        varying=g.groupby("person").y.nunique()
        people=varying[varying==2].index
        vals=[]
        for who in people:
            te=g[g.person==who];tr=g[g.person!=who]
            result=scores(tr,te,BASE+["back_perm","front_perm"],["aligned_excess"])
            vals.append(result.gain.mean())
        out[name+" variable reporters"]=len(people)
        out[name+" timing gain among variable reporters"]=mean(vals)
    return out


if __name__ == "__main__":
    run(compute)

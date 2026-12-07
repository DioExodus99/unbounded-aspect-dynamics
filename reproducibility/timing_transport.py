"""Transport a fixed unsigned-lag curve across independently deposited tasks."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from perspective_stats import mean
from timing_behavior import field
from timing_transients import records


def cohorts(root):
    a=records(root,"same").copy()
    b=field(root,2).copy()
    c=field(root,3).copy()
    a["milliseconds"]=1000*a.lag.abs()
    for d in (b,c):
        d["milliseconds"]=d.soa.abs()
    return a,b,c


def evaluate(train,test):
    # Stay inside the common physical support. Distinct sampling grids are intentional.
    upper=min(train.milliseconds.max(),test.milliseconds.max())
    train=train[train.milliseconds<=upper];test=test[test.milliseconds<=upper]
    def design(d):
        x=d.milliseconds.to_numpy()/100
        return np.column_stack([x,x*x])
    weights=1/train.groupby("person").answer.transform("size");weights=weights/weights.mean()
    model=LogisticRegression(C=1,max_iter=500).fit(design(train),train.answer,sample_weight=weights)
    baseline=np.average(train.answer,weights=weights)
    predicted=model.predict_proba(design(test))[:,1]
    result=test[["person","answer"]].copy()
    result["gain"]=(result.answer-baseline)**2-(result.answer-predicted)**2
    result["bias"]=predicted-result.answer
    return result.groupby("person")[["gain","bias"]].mean()

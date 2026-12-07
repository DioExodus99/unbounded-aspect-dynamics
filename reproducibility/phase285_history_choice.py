"""Can previous stimulus and previous choice be separated in the order task."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,1).dropna(subset=["prev_lag","prev_answer"]).copy()
    d["prev_sign"]=np.sign(d.prev_lag)
    v=matched(d,d.prev_answer==1,strata=("soa","vf","prev_sign"))
    return {"Previous choice effect conditional on previous order sign and current stimulus":mean(v)}


if __name__ == "__main__":
    run(compute)

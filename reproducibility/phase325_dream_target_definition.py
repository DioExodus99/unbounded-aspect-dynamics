"""Can changing the definition of a positive report change the predicted benefit."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    g=d[d.study=="oudiette"].copy();out={}
    for label,y in [("detailed",g.report==2),("any affirmed experience",g.report>0)]:
        v=g.assign(y=y.astype(int))
        r=loo(v,BASE+["back_perm","front_perm"],["aligned_excess"])
        out[label+" positive records"]=int(y.sum())
        out[label+" added timing gain"]=mean(r.gain)
    return out


if __name__ == "__main__":
    run(compute)

"""Does the dream timing score survive re-pairing neural records with report labels."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    g=d[d.study=="zhang"].copy()
    def associate(v):
        return report_diff(v,"aligned_excess").mean()
    obs=associate(g);rng=np.random.default_rng(328);null=[]
    for k in range(150):
        v=g.copy();v["y"]=v.groupby(["person","stage"]).y.transform(lambda x:rng.permutation(x.to_numpy()))
        null.append(associate(v))
    return {"Observed matched timing contrast (bits)":float(obs),"Conditional shuffle mean":float(np.mean(null)),"Shuffle 2.5th percentile":float(np.quantile(null,.025)),"Shuffle 97.5th percentile":float(np.quantile(null,.975))}


if __name__ == "__main__":
    run(compute)

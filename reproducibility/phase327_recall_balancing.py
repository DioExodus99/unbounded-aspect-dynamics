"""Does a result change when rare and common dream reports count equally."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for name,g in d.groupby("study"):
        rows=[]
        for who,te in g.groupby("person"):
            if te.y.nunique()<2:continue
            r=scores(g[g.person!=who],te,BASE,["back_phrases"])
            rows.append([r.gain.mean(),r.gain.groupby(te.y).mean().mean()])
        a,b=np.array(rows).T
        out[name+" per-person class-balanced phrase gain"]=mean(b)
        out[name+" balanced minus ordinary gain in same people"]=mean(b-a)
    return out


if __name__ == "__main__":
    run(compute)

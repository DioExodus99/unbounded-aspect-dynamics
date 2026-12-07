"""Does an observer’s susceptibility rank carry from the laboratory to the web."""
import numpy as np
from scipy.stats import spearmanr
from timing_behavior import flashes,flash_rate,mean
from perspective_stats import run


def compute(root):
    v=flashes(root)
    ids=v.groupby("person").setting.nunique()
    d=v[v.person.isin(ids[ids==2].index)]
    out={}
    for name in ("Fission","Fusion"):
        p=d[(d.condition==name)&(d.offset.abs()==.1)].groupby(["person","setting"]).rate.mean().unstack()
        out[name+" paired people"]=len(p)
        out[name+" near-offset rank correlation"]=float(spearmanr(p.lab,p.online).statistic)
    return out


if __name__ == "__main__":
    run(compute)

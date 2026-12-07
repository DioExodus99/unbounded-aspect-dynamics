"""Does a timing-dependent error survive at an intermediate separation."""
import numpy as np
from scipy.stats import spearmanr
from timing_behavior import flashes,flash_rate,mean
from perspective_stats import run


def compute(root):
    v=flashes(root)
    ids=v.groupby("person").setting.nunique()
    d=v[v.person.isin(ids[ids==2].index)]
    out={}
    for k in ("Fission","Fusion","UnimodalVis"):
        b=flash_rate(d,k,d.offset.abs()==.2);a=flash_rate(d,k,d.offset.abs()==.4)
        out[k+" 200 minus 400 ms"]=mean(b-a)
    return out


if __name__ == "__main__":
    run(compute)

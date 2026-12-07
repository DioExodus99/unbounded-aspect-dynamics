"""Can a second beep make one flash look like two, and does timing matter."""
import numpy as np
from scipy.stats import spearmanr
from timing_behavior import flashes,flash_rate,mean
from perspective_stats import run


def compute(root):
    v=flashes(root)
    ids=v.groupby("person").setting.nunique()
    d=v[v.person.isin(ids[ids==2].index)]
    out={}
    for setting,g in d.groupby("setting"):
        a=flash_rate(g,"Fission",g.offset.abs()==.1);b=flash_rate(g,"Fission",g.offset.abs()==.4)
        out[setting+" second-flash reports at 100 ms"]=mean(a)
        out[setting+" at 400 ms"]=mean(b)
        out[setting+" paired near minus far"]=mean(a-b)
    return out


if __name__ == "__main__":
    run(compute)

"""Does the near-to-far flash effect depend on one influential observer."""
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
        x=flash_rate(d,name,d.offset.abs()==.1)-flash_rate(d,name,d.offset.abs()==.4)
        leave=(x.sum()-x)/(len(x)-1)
        out[name+" minimum after omitting one person"]=float(leave.min())
        out[name+" maximum after omitting one person"]=float(leave.max())
    return out


if __name__ == "__main__":
    run(compute)

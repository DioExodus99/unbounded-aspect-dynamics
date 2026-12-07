"""Could visual counting limits alone account for the missing-flash effect."""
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
        near=g.offset.abs()==.1;far=g.offset.abs()==.4
        delta=lambda k:flash_rate(g,k,near)-flash_rate(g,k,far)
        out[setting+" visual-only error change"]=mean(delta("UnimodalVis"))
        out[setting+" fusion change above visual-only change"]=mean(delta("Fusion")-delta("UnimodalVis"))
    return out


if __name__ == "__main__":
    run(compute)

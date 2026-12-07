"""Do matching audiovisual counts also generate the same timing-related errors."""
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
        c=flash_rate(g,"Congruent",near)-flash_rate(g,"Congruent",far)
        f=flash_rate(g,"Fission",near)-flash_rate(g,"Fission",far)
        out[setting+" congruent error change"]=mean(c)
        out[setting+" fission change beyond matching control"]=mean(f-c)
    return out


if __name__ == "__main__":
    run(compute)

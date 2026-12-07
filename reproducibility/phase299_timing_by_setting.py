"""Does collection setting change the effect of timing itself."""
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
        spans={}
        for setting,g in d.groupby("setting"):
            spans[setting]=flash_rate(g,name,g.offset.abs()==.1)-flash_rate(g,name,g.offset.abs()==.4)
        out[name+" online minus lab timing effect"]=mean(spans["online"]-spans["lab"])
    return out


if __name__ == "__main__":
    run(compute)

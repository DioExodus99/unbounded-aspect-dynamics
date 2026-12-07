"""Is one timing function sufficient for the two opposite flash-count errors."""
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
        def span(k):return flash_rate(g,k,g.offset.abs()==.1)-flash_rate(g,k,g.offset.abs()==.4)
        out[setting+" fission-minus-fusion timing contrast"]=mean(span("Fission")-span("Fusion"))
    return out


if __name__ == "__main__":
    run(compute)

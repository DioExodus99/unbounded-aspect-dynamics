"""Can two settings agree on the average while differing for individuals."""
import numpy as np
from scipy.stats import spearmanr
from timing_behavior import flashes,flash_rate,mean
from perspective_stats import run


def compute(root):
    v=flashes(root)
    ids=v.groupby("person").setting.nunique()
    d=v[v.person.isin(ids[ids==2].index)]
    p=d[d.condition=="Fission"].groupby(["person","setting"]).rate.mean().unstack()
    diff=p.online-p.lab
    return {"Mean signed online minus lab fission fraction":mean(diff),"Mean absolute within-person difference":mean(diff.abs()),"Largest individual absolute difference":float(diff.abs().max())}


if __name__ == "__main__":
    run(compute)

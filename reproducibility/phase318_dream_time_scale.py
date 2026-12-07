"""Does coarser temporal sampling change the dream-recall association."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    v=d.copy();v["scale_change"]=v.back_slowperm-v.back_perm
    return {name+" recall contrast on 50-minus-10 ms entropy":mean(report_diff(g,"scale_change")) for name,g in v.groupby("study")}


if __name__ == "__main__":
    run(compute)

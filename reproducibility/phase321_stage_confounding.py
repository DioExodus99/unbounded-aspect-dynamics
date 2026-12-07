"""How much does sleep-stage matching change a neural report contrast."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for name,g in d.groupby("study"):
        a=report_diff(g,"back_perm",False);b=report_diff(g,"back_perm",True)
        out[name+" matched minus pooled, same eligible people"]=mean(b-a.reindex(b.index))
    return out


if __name__ == "__main__":
    run(compute)

"""Can local EEG order predict recalled detail in observers the model has never seen."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for name,g in d.groupby("study"):
        r=loo(g,BASE,["back_perm","front_perm"])
        out[name+" held-out gain over stage and ocular features"]=mean(r.gain)
    return out


if __name__ == "__main__":
    run(compute)

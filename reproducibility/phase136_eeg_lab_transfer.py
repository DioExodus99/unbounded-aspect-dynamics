"""Do two EEG features generalize across laboratories?."""
import numpy as np
import pandas as pd
from perspective_neural import signals, loss_change
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=signals(root).dropna(subset=["detail"])
    out={}
    for source,target in [("zhang","oudiette"),("oudiette","zhang")]:
        tr=d[d.study==source]
        te=d[(d.study==target)&d.stage.isin(tr.stage.unique())].copy()
        te["gain"]=loss_change(tr,te,["O1_late_slow","O1_late_alpha"])
        out[f"{source} to {target}, Brier gain"]=mean(te.groupby("person").gain.mean())
        out[f"{source} to {target}, eligible reports"]=len(te)
    return out


if __name__ == "__main__":
    run(compute)

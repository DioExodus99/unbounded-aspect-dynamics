"""Does scalp activity improve report prediction beyond stage and eye activity in a new observer?."""
import numpy as np
import pandas as pd
from perspective_neural import signals, loss_change
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    z=signals(root).query("study=='zhang'").dropna(subset=["detail"])
    delta=[]
    for person,te in z.groupby("person"):
        tr=z[z.person!=person]
        delta.append(float(loss_change(tr,te,["O1_late_slow","O1_late_alpha"]).mean()))
    return {"Held-out Brier reduction from two O1 features":mean(delta),"Observers with lower loss":sum(x>0 for x in delta)}


if __name__ == "__main__":
    run(compute)

"""Does a participant with higher waking complexity also rank higher under sedation."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    p=d.groupby(["person","state"]).back_perm.mean().unstack()
    return {"People paired":len(p),"Spearman eyes closed vs sedation":float(spearmanr(p.EC,p.SED).statistic),"Spearman eyes open vs closed":float(spearmanr(p.EO,p.EC).statistic)}


if __name__ == "__main__":
    run(compute)

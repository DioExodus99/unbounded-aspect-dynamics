"""Do short recordings stay equally stationary across waking and sedation."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    v=d.copy();v["absolute_change"]=v.back_half_change.abs()
    return {"SED minus eyes closed, absolute entropy drift between halves":pair(v,"absolute_change","SED","EC"),"Signed drift difference":pair(v,"back_half_change","SED","EC")}


if __name__ == "__main__":
    run(compute)

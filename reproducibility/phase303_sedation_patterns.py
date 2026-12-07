"""Do the short sequences of neural voltage changes become more ordered under sedation."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    return {"SED minus eyes closed, posterior normalized ordinal entropy":pair(d,"back_perm","SED","EC"),"SED minus eyes open":pair(d,"back_perm","SED","EO"),"Recordings passing signal checks":len(d)}


if __name__ == "__main__":
    run(compute)

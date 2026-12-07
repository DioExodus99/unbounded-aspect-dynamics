"""Does simply counting sign changes capture the state dependence."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    return {"SED minus eyes closed, posterior median-crossing fraction":pair(d,"back_transitions","SED","EC"),"SED minus eyes closed, frontal fraction":pair(d,"front_transitions","SED","EC")}


if __name__ == "__main__":
    run(compute)

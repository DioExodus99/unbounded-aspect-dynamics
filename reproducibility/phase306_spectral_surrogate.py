"""Does preserving the power spectrum explain the phrase-count difference."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    return {"Posterior state difference after subtracting phase-scrambled count":pair(d,"back_excess","SED","EC"),"Frontal state difference after subtracting phase-scrambled count":pair(d,"front_excess","SED","EC")}


if __name__ == "__main__":
    run(compute)

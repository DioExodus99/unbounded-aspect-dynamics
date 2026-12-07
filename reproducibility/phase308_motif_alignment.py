"""Are frontal and posterior patterns related beyond what a time shift preserves."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    return {"SED minus eyes closed, raw joint motif information (bits)":pair(d,"motif_information","SED","EC"),"SED minus eyes closed after shift correction (bits)":pair(d,"aligned_excess","SED","EC")}


if __name__ == "__main__":
    run(compute)

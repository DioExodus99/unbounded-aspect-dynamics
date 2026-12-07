"""Can ordinary eye opening alter scalp complexity in awake people."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    return {"Eyes open minus closed, posterior ordinal entropy":pair(d,"back_perm","EO","EC"),"Eyes open minus closed, eye-channel ordinal entropy":pair(d,"eye_perm","EO","EC"),"Eyes open minus closed, phrase count":pair(d,"back_phrases","EO","EC")}


if __name__ == "__main__":
    run(compute)

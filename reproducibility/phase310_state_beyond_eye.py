"""Does scalp temporal complexity add state information beyond the eye channel."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    out={}
    for baseline in ["EO","EC"]:
        s=state_cv(d,["eye_perm","eye_rms"],["back_perm","front_perm"],awake=baseline)
        out[baseline+" gain from scalp ordinal entropy"]=mean(s.gain)
    return out


if __name__ == "__main__":
    run(compute)

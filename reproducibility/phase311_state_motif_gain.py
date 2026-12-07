"""Does paired motif timing improve state predictions once local patterns are known."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    r=state_cv(d,["eye_perm","back_perm","front_perm"],["aligned_excess"])
    return {"Local-feature Brier loss":mean(r.base),"Plus joint timing Brier loss":mean(r.extra),"Paired Brier improvement":mean(r.gain)}


if __name__ == "__main__":
    run(compute)

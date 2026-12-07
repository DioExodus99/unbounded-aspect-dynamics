"""Does phrase parsing improve on the number of local sign changes."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    r=state_cv(d,["eye_perm","back_transitions","front_transitions"],["back_phrases","front_phrases"])
    return {"Held-out gain adding dictionary counts beyond crossings":mean(r.gain)}


if __name__ == "__main__":
    run(compute)

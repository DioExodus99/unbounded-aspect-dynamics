"""Does a spectral classifier depend on the waking baseline?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root)
    out={}
    for awake in ["EO","EC"]:
        v=state_cv(d,["VEOG_slow"],["O1_alpha","F3_slow"],awake=awake)
        out[awake+" comparison, gain over ocular model"]=mean(v.gain)
    return out


if __name__ == "__main__":
    run(compute)

"""Does the apparent neural complexity change depend on the time scale sampled."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    v=d.copy();v["spacing_gain"]=v.back_slowperm-v.back_perm
    return {"SED minus eyes closed, ordinal entropy at 50 ms spacing":pair(v,"back_slowperm","SED","EC"),"Between-state difference in 50-minus-10 ms entropy":pair(v,"spacing_gain","SED","EC")}


if __name__ == "__main__":
    run(compute)

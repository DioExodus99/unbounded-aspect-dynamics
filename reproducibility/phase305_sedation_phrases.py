"""Does an information-compression measure give a state contrast on the same waveforms."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    return {"Posterior SED minus eyes closed, phrases per 500 binary samples":pair(d,"back_phrases","SED","EC"),"Frontal SED minus eyes closed":pair(d,"front_phrases","SED","EC")}


if __name__ == "__main__":
    run(compute)

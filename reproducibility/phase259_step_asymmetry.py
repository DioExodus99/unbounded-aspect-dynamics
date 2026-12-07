"""At equal offset magnitude does the direction of delay change the answer."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"same")
    neg=by_person(d,(d.lag<-.10)&(d.lag>-.24));pos=by_person(d,(d.lag>.10)&(d.lag<.24))
    return {"Negative-lag minus positive-lag simultaneous fraction, matched magnitudes":mean(neg-pos)}


if __name__ == "__main__":
    run(compute)

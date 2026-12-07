"""Does a zero-lag order choice measure the same quantity as a simultaneity judgment."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"order")
    s=records(root,"same");a=by_person(d,d.lag==0);b=by_person(s,s.lag==0)
    return {"Probability of order code 1 at zero":mean(a),"Probability of simultaneous report at zero":mean(b),"Paired difference of response probabilities":mean(b-a)}


if __name__ == "__main__":
    run(compute)

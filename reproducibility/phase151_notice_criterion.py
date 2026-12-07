"""Is reporting an unexpected item as simple as detecting its presence?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,2)
    present=d[d.present].seen; absent=d[~d.present].seen
    h=(present.sum()+.5)/(len(present)+1);f=(absent.sum()+.5)/(len(absent)+1)
    return {"Hit probability":rate(present),"False-alarm probability":rate(absent),"Equal-variance detection d-prime":float(norm.ppf(h)-norm.ppf(f)),"Decision criterion c":float(-(norm.ppf(h)+norm.ppf(f))/2)}


if __name__ == "__main__":
    run(compute)

"""Does maximal confidence in a denial eliminate location information?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,3).query("not seen")
    return {"Highest certainty denial, correct side":rate(d[d.certainty==3].correct),"Other certainty levels, correct side":rate(d[d.certainty<3].correct)}


if __name__ == "__main__":
    run(compute)

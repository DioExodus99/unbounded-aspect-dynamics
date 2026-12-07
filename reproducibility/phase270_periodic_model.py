"""Does a two-peak timing model generalize better than a one-peak clock."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"pulse")
    def one(x):return np.column_stack([np.cos(x.lag),np.sin(x.lag)])
    def two(x):return np.column_stack([one(x),np.cos(2*x.lag),np.sin(2*x.lag)])
    return heldout(d,one,two)


if __name__ == "__main__":
    run(compute)

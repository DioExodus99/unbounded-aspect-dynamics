"""Is the absolute starting phase sufficient to explain the relative-phase effect."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"pulse")
    def absolute(x):return np.column_stack([np.sin(x.Phase_offset),np.cos(x.Phase_offset),np.sin(2*x.Phase_offset),np.cos(2*x.Phase_offset)])
    def joint(x):return np.column_stack([absolute(x),np.sin(2*x.lag),np.cos(2*x.lag)])
    return heldout(d,absolute,joint)


if __name__ == "__main__":
    run(compute)

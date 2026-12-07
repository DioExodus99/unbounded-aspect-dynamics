"""Can a direction-blind timing model predict a new observer."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"same")
    def base(x):return np.column_stack([x.lag.abs(),x.lag**2])
    def rich(x):return np.column_stack([base(x),x.lag])
    return heldout(d,base,rich)


if __name__ == "__main__":
    run(compute)

"""Does a higher confidence in physical order coincide with faster responses."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"order")
    a=d.loc[d.lag.abs()<.06].groupby("person").RT.median();b=d.loc[d.lag.abs()>.34].groupby("person").RT.median()
    return {"Near-zero minus extreme median response time, recorded seconds":mean(a-b)}


if __name__ == "__main__":
    run(compute)

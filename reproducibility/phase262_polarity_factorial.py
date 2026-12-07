"""Do the two component polarities affect synchrony reports nonadditively."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"same")
    def contrast(region):
        cell=d.loc[region].groupby(["person","gain1","gain2"]).answer.mean().unstack(["gain1","gain2"])
        return cell[1,1]-cell[1,0]-cell[0,1]+cell[0,0]
    a=contrast(d.lag.abs()<.001);b=contrast(d.lag.abs()>.39)
    return {"Polarity interaction at zero":mean(a),"At extreme offsets":mean(b),"Difference between interactions":mean(a-b)}


if __name__ == "__main__":
    run(compute)

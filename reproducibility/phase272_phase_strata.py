"""Can the half-cycle effect be explained by pooling different starting phases."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"pulse")
    v=d.copy();v["portion"]=(v.Phase_offset>=np.pi).astype(int)
    out={}
    for i,g in v.groupby("portion"):
        a=by_person(g,np.isclose(g.lag,np.pi));b=by_person(g,np.isclose(g.lag,np.pi/2))
        out[f"Starting-phase half {i+1}, inverted minus quarter-cycle"]=mean(a-b)
    return out


if __name__ == "__main__":
    run(compute)

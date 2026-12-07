"""Does reversing the polarity of one step abolish the timing effect."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"same")
    out={}
    for label,match in [("equal gain codes",d.gain1==d.gain2),("opposite gain codes",d.gain1!=d.gain2)]:
        out[label+" zero minus 400 ms"]=mean(by_person(d,match&(d.lag==0))-by_person(d,match&(d.lag.abs()>.39)))
    return out


if __name__ == "__main__":
    run(compute)

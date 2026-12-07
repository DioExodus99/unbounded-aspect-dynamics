"""Does a temporal signal still alter motion reports in peripheral vision."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,3);out={}
    for vf,g in d.groupby("vf"):
        out[vf+" zero minus distant bounce fraction"]=mean(per(g,g.soa==0)-per(g,g.soa.abs()==510))
    return out


if __name__ == "__main__":
    run(compute)

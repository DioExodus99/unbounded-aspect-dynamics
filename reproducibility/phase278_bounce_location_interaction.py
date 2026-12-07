"""Does location change the timing effect over and above baseline bounce reports."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,3);parts={}
    for name,g in d.groupby("vf"):
        parts[name]=per(g,g.soa==0)-per(g,g.soa.abs()==510)
    return {"Peripheral minus central, difference in timing contrasts":mean(parts["periphery"]-parts["center"])}


if __name__ == "__main__":
    run(compute)

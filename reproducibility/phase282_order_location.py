"""Is a change of retinal location visible in order judgments near simultaneity."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,1);v=d[d.soa.abs()<=60]
    x=matched(v,v.vf=="center",strata=("soa",))
    return {"Central minus peripheral vision-leads response, matched near-zero signed offsets":mean(x)}


if __name__ == "__main__":
    run(compute)

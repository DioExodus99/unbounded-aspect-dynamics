"""Do current cue location and signed delay improve prediction in new observers."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,3)
    def base(x):return np.column_stack([np.abs(x.soa),x.soa**2])
    def rich(x):return np.column_stack([base(x),x.soa,(x.vf=="periphery").astype(float),x.soa.abs()*(x.vf=="periphery")])
    return heldout(d,base,rich)


if __name__ == "__main__":
    run(compute)

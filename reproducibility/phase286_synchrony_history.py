"""Does timing history shift the two sides of the simultaneity curve differently."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,2).dropna(subset=["prev_lag"]);d=d[d.prev_lag!=0]
    out={}
    for sign in [-1,1]:
        v=d[(np.sign(d.soa)==sign)&(d.soa.abs().isin([60,130,260]))]
        out[f"Previous vision-first minus audio-first, current sign {sign}"]=mean(matched(v,v.prev_lag>0))
    return out


if __name__ == "__main__":
    run(compute)

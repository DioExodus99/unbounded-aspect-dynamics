"""Do the same delay magnitudes have the same effect on two different perceptions."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    out={}
    for e,label in [(2,"simultaneous"),(3,"bounce")]:
        d=field(root,e);zero=per(d,d.soa==0)
        out[label+" zero-to-130 ms change"]=mean(zero-per(d,d.soa.abs()==130))
        out[label+" zero-to-510 ms change"]=mean(zero-per(d,d.soa.abs()==510))
    return out


if __name__ == "__main__":
    run(compute)

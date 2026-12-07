"""Does sound timing change the apparent motion of two crossing objects."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,3);a=per(d,d.soa==0);b=per(d,d.soa.abs()==510)
    return {"Observers with archived trials":len(a),"Zero-lag bounce-report fraction":mean(a),"At 510 ms in either direction":mean(b),"Paired difference":mean(a-b)}


if __name__ == "__main__":
    run(compute)

"""How stable is the timing effect from the start to the end of a session."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    out={}
    for e,name in [(2,"simultaneity"),(3,"motion")]:
        d=field(root,e)
        def effect(v):return per(v,v.soa==0)-per(v,v.soa.abs()==510)
        out[name+" late minus early timing effect"]=mean(effect(d[d.block>=3])-effect(d[d.block<3]))
    return out


if __name__ == "__main__":
    run(compute)

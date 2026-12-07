"""Is there evidence of left-right spatial specificity in the motion illusion."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,3);out={}
    for loc in ("left","right"):
        g=d[d.location==loc];out[loc]=per(g,g.soa==0)-per(g,g.soa.abs()==510)
    return {"Left minus right timing effect on bounce reports":mean(out["left"]-out["right"])}


if __name__ == "__main__":
    run(compute)

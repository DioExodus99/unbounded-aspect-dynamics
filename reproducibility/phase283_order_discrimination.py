"""Can observers discriminate order at long offsets in both visual fields."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,1);out={}
    for vf,g in d.groupby("vf"):
        correct=g.answer.eq(g.soa>0)
        out[vf+" far accuracy"]=mean(correct[g.soa.abs()==510].groupby(g.person).mean())
        out[vf+" near accuracy"]=mean(correct[g.soa.abs()==10].groupby(g.person).mean())
    return out


if __name__ == "__main__":
    run(compute)

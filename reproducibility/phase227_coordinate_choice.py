"""Can changing the choice of coordinates change the measured synergy?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    p=list(product((0,1),repeat=2));a,b=map(list,zip(*p));y=[u^v for u,v in p]
    q=[(u,u^v) for u,v in p];c,d=map(list,zip(*q));assert len(set(q))==len(set(p))
    return {"Original two-channel net synergy (bits)":net_joint(a,b,y),"Recoded two-channel net synergy (bits)":net_joint(c,d,y),"Joint information before recoding (bits)":mi(p,y),"Joint information after recoding (bits)":mi(q,y)}


if __name__ == "__main__":
    run(compute)

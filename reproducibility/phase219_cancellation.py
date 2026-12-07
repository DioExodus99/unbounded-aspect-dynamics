"""Can synergy be hidden by simultaneous redundancy?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    v=list(product((0,1),repeat=3))
    a=[(z,x) for z,x,w in v];b=[(z,w) for z,x,w in v];y=[(z,x^w) for z,x,w in v]
    return {"Joint information (bits)":mi(list(zip(a,b)),y),"Sum of individual information (bits)":mi(a,y)+mi(b,y),"Net joint surplus (bits)":net_joint(a,b,y),"Recoverable parity bits given both inputs":entropy([x^w for z,x,w in v])}


if __name__ == "__main__":
    run(compute)

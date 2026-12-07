"""Does positive joint information require a nonlinear physical combination?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    p=list(product(range(2),repeat=2));a,b=map(list,zip(*p));y=[x+z for x,z in p]
    return {"Joint information about the sum (bits)":mi(p,y),"Joint minus individual information (bits)":net_joint(a,b,y),"Interaction contrast on numerical output scale":y[3]-y[2]-y[1]+y[0]}


if __name__ == "__main__":
    run(compute)

"""Can a distributed process survive loss of either component?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    p=list(product((0,1),repeat=2))
    out={}
    for name,f in [("backup (OR)",lambda a,b:a|b),("joint requirement (AND)",lambda a,b:a&b)]:
        y=[f(a,b) for a,b in p]
        out[name+" output with one intact path"]=int(f(0,1))
        out[name+" output with neither path"]=int(f(0,0))
        out[name+" two-input intervention contrast"]=y[3]-y[2]-y[1]+y[0]
    return out


if __name__ == "__main__":
    run(compute)

"""Can a pair perform a joint computation while its two inputs are uncorrelated?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    p=list(product((0,1),repeat=2));a,b=map(list,zip(*p));y=[u^v for u,v in p]
    return {"Pearson input correlation":float(np.corrcoef(a,b)[0,1]),"Input mutual information (bits)":mi(a,b),"Pair information about output (bits)":mi(p,y)}


if __name__ == "__main__":
    run(compute)

"""Does a measured core have to change whenever experience changes?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    p=list(product((0,1),repeat=2));support=[1]*4
    contents=[a^b for a,b in p]
    gated=[on*x for on,x in zip(support,contents)]
    return {"Information in constant supporting variable about varying content (bits)":mi(support,gated),"Content information when support is present (bits)":entropy(gated),"Content information when supporting gate is disabled (bits)":entropy([0*x for x in contents])}


if __name__ == "__main__":
    run(compute)

"""Can perfect synchrony arise without direct communication?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    p=list(product((0,1),repeat=2));drive=[z for z,w in p];a=drive;b=drive
    conditional=np.mean([mi([x for x,z in zip(a,drive) if z==v],[x for x,z in zip(b,drive) if z==v]) for v in (0,1)])
    return {"Unconditional mutual information between outputs (bits)":mi(a,b),"Information conditional on the generator (bits)":float(conditional),"Direct links between the outputs in the specified graph":0}


if __name__ == "__main__":
    run(compute)

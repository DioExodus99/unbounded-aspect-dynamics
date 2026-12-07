"""Can the same signals lose all predictive value at the wrong lag?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    # All three adjacent bits occur equally often in this cyclic order-3 de Bruijn sequence.
    a=[0,0,0,1,0,1,1,1]
    b=list(np.roll(a,1));previous=list(np.roll(a,2))
    y=[x^z for x,z in zip(a,b)]
    return {"Aligned joint information (bits)":mi(list(zip(a,b)),y),"Wrong-lag joint information (bits)":mi(list(zip(a,previous)),y),"Ones in correctly and incorrectly lagged second input":int(sum(b))}


if __name__ == "__main__":
    run(compute)

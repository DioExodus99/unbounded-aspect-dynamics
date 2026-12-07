"""Can identical observed joint information conceal different causal mechanisms?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    p=list(product((0,1),repeat=2));x=[a^b for a,b in p]
    # Circuit C reads a,b; system H draws a latent pair and independently copies all observed columns.
    intervention_c=[0^b for a,b in p]
    intervention_h=x
    return {"Observational output agreement fraction":1.0,"Causal circuit: fraction of outputs changed by forcing A to zero":float(np.mean(np.array(intervention_c)!=x)),"Hidden-copy circuit: fraction changed after same intervention":float(np.mean(np.array(intervention_h)!=x)),"Observational joint MI in either (bits)":mi(p,x)}


if __name__ == "__main__":
    run(compute)

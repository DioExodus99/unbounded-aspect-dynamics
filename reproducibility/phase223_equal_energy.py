"""Can equal total signal power produce different joint behavior?."""
import numpy as np
from itertools import product
from action_information import entropy,mi,net_joint
from perspective_stats import run


def compute(root):
    a=np.array([1.,1.,-1.,-1.]);b=a.copy();c=-a
    return {"Aligned sum of separate channel powers":float(np.mean(a*a+b*b)),"Opposed sum of separate channel powers":float(np.mean(a*a+c*c)),"Aligned mean squared combined signal":float(np.mean((a+b)**2)),"Opposed mean squared combined signal":float(np.mean((a+c)**2))}


if __name__ == "__main__":
    run(compute)

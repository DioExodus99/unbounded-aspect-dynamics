"""What answer biases remain when the unexpected object is absent?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,5).query("not present and not seen")
    return {"Choosing green on absent trials":rate(d.response_IBcolor=="green"),"Choosing circle on absent trials":rate(d.response_IBshape=="circle"),"Choosing left on absent trials":rate(d.response_IBlocation=="left")}


if __name__ == "__main__":
    run(compute)

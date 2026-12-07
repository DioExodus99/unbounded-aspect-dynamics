"""Can someone deny noticing a bar yet locate it?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,1).query("present and not seen")
    return {"Correct side after a no response":rate(d.correct),"Accuracy balancing left/right targets":balanced(d,"target","correct"),"Uniform two-choice baseline":.5}


if __name__ == "__main__":
    run(compute)

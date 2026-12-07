"""Can the color of an unreported object be recovered?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,2).query("present and not seen")
    return {"Correct red or blue after a no response":rate(d.correct),"Accuracy balancing the two colors":balanced(d,"target","correct")}


if __name__ == "__main__":
    run(compute)

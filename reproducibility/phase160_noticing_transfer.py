"""How much of the noticing contrast transfers between moving-object experiments?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    out={}
    for e in (4,5):
        d=trials(root,e).query("present")
        for f in ("shape","location","color"):
            out[f"Experiment {e}, yes-minus-no {f} accuracy"]=float(d[d.seen][f].mean()-d[~d.seen][f].mean())
    return out


if __name__ == "__main__":
    run(compute)

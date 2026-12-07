"""Can the order of later questions affect what is recoverable?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,5).query("present and not seen")
    out={}
    for f in ["color","location","shape"]:
        first=d.questionOrder.str.startswith(f)
        last=d.questionOrder.str.endswith(f)
        out[f"{f}: first minus last accuracy"]=float(d[first][f].mean()-d[last][f].mean())
    return out


if __name__ == "__main__":
    run(compute)

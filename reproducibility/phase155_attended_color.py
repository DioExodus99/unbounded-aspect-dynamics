"""Does attending to a matching color change noticing?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,4).query("present")
    match=d.IBcolor.eq(d.attended_color)
    return {"Object matched the attended color, noticing":rate(d[match].seen),"Object differed in color, noticing":rate(d[~match].seen),
            "Match-minus-mismatch noticing fraction":float(d[match].seen.mean()-d[~match].seen.mean())}


if __name__ == "__main__":
    run(compute)

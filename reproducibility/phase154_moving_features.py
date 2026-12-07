"""Do unexpected moving objects leave the same information about every feature?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,4).query("present and not seen")
    return {f"Correct {f} among non-noticers":rate(d[f]) for f in ("shape","location","color")}


if __name__ == "__main__":
    run(compute)

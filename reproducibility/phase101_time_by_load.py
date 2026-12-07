"""When does more time help most?."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=color(root).query("task=='estimation'")
    c=d.groupby(["person","setsize","encoding"]).error_deg.mean().unstack()
    gain=(c[.05]-c[.5]).unstack()
    return {"Extra time benefit at six minus one item (degrees)":mean(gain[6]-gain[1])}


if __name__ == "__main__":
    run(compute)

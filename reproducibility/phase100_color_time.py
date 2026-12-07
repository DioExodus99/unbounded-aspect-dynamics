"""Does additional viewing time recover color detail?."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=color(root).query("task=='estimation'")
    return {"500 minus 50 ms, angular error in degrees":contrast(d,"encoding","error_deg",.5,.05,["setsize"])}


if __name__ == "__main__":
    run(compute)

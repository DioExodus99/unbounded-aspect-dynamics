"""Does adding more colors reduce precision?."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=color(root).query("task=='estimation'")
    return {"Six minus one item, angular error in degrees":contrast(d,"setsize","error_deg",6,1,["encoding"])}


if __name__ == "__main__":
    run(compute)

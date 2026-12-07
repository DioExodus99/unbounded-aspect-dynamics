"""Does remembered clarity follow memory load in a second sample?."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    out={}
    for e in (1,2):
        d=color(root,e).query("task=='visibility'")
        out[f"Experiment {e}: six minus one item (rating points)"]=contrast(d,"setsize","response",6,1,["encoding"])
    return out


if __name__ == "__main__":
    run(compute)

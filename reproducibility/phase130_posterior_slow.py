"""Does posterior slow activity differ before a remembered experience?."""
import numpy as np
import pandas as pd
from perspective_neural import signals, loss_change
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=signals(root)
    z=d[d.study=="zhang"].dropna(subset=["detail"])
    return {"O1 slow-power fraction, recalled content minus no content":contrast(z,"detail","O1_late_slow",1,0,["stage"])}


if __name__ == "__main__":
    run(compute)

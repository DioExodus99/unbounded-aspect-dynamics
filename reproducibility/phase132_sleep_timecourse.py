"""Does the approach to awakening carry a different slow-power signal?."""
import numpy as np
import pandas as pd
from perspective_neural import signals, loss_change
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    z=signals(root).query("study=='zhang'").copy()
    z["slope"]=z.O1_late_slow-z.O1_early_slow
    return {"Late minus early O1 slow fraction, content minus no content":contrast(z,"detail","slope",1,0,["stage"])}


if __name__ == "__main__":
    run(compute)

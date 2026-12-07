"""Is the report association spatially specific for alpha power?."""
import numpy as np
import pandas as pd
from perspective_neural import signals, loss_change
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    z=signals(root).query("study=='zhang'").copy()
    z["back_front"]=z.O1_late_alpha-z.Fp1_late_alpha
    return {"O1 minus Fp1 alpha gradient, content minus no content":contrast(z,"detail","back_front",1,0,["stage"]),
            "O1 alpha fraction, content minus no content":contrast(z,"detail","O1_late_alpha",1,0,["stage"])}


if __name__ == "__main__":
    run(compute)

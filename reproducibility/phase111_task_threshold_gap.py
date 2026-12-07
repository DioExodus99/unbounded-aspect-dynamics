"""Does the requested discrimination change the gap between fitted thresholds?."""
import numpy as np
from perspective_mask import trials, fits
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    f=fits(root)
    g={k:sum(f[f"{k}{c}_s_thres"]-f[f"{k}{c}_o_thres"] for c in (2,3))/2 for k in ("a","c")}
    return {"Subjective minus objective, detection (ms)":mean(g["a"]),"Subjective minus objective, case (ms)":mean(g["c"]),
            "Case minus detection in threshold gap (ms)":mean(g["c"]-g["a"])}


if __name__ == "__main__":
    run(compute)

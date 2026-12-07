"""How much does physical contrast shift the detection threshold?."""
import numpy as np
from perspective_mask import trials, fits
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    f=fits(root)
    return {f"High minus low contrast in detection, {name} threshold (ms)":mean(f[f"a3_{k}_thres"]-f[f"a2_{k}_thres"]) for k,name in [("o","objective"),("s","subjective")]}


if __name__ == "__main__":
    run(compute)

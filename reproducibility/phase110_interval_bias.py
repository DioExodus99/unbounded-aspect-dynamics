"""Does the chosen interval bias minimum-visibility guesses?."""
import numpy as np
from perspective_mask import trials, fits
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=trials(root).query("pas==1")
    d=d.assign(first=d.response.eq(1),presentfirst=d.target.eq(1))
    p=d.groupby("person")[["first","presentfirst"]].mean()
    return {"Fraction choosing first interval":mean(p["first"]),"Fraction target in first interval":mean(p.presentfirst),
            "Excess first-interval choices over first-interval targets":mean(p["first"]-p.presentfirst)}


if __name__ == "__main__":
    run(compute)

"""Matching a remembered hue without naming it."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=color(root).query("task=='estimation' and setsize==1")
    by=d.groupby("person").error_deg.mean()
    return {"Mean absolute angular error (degrees)":mean(by),"Uniform random matching benchmark (degrees)":90,
            "Advantage over uniform guessing (degrees)":mean(90-by),"Color-wheel trials":len(d)}


if __name__ == "__main__":
    run(compute)

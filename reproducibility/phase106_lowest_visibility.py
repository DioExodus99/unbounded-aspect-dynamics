"""Can a correct decision accompany the lowest visibility rating?."""
import numpy as np
from perspective_mask import trials, fits
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=trials(root).query("pas==1")
    return {**{f"Fraction correct at minimum visibility, task {k}":mean(g.groupby("person").correct.mean()) for k,g in d.groupby("task")},
            "Two-interval chance level":.5,"Eligible scored trials":len(d)}


if __name__ == "__main__":
    run(compute)

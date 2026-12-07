"""Does a frontal–posterior correlation survive a time-shift control?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root);d["excess"]=d.OF_corr.abs()-d.OF_corr_shift.abs()
    return {k+" same-time minus one-second-shift absolute correlation":mean(g.groupby("person").excess.mean()) for k,g in d.groupby("state")}


if __name__ == "__main__":
    run(compute)

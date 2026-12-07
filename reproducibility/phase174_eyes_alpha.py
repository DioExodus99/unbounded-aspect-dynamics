"""Does closing the eyes change a candidate marker during wakefulness?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root)
    return {"Eyes closed minus open occipital alpha fraction":pair(d,"O1_alpha","EC","EO"),"Eyes closed minus open frontal alpha fraction":pair(d,"F3_alpha","EC","EO")}


if __name__ == "__main__":
    run(compute)

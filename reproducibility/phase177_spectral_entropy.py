"""Does the frequency distribution become less diverse during sedation?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root)
    return {"Sedation minus eyes closed, O1 normalized spectral entropy":pair(d,"O1_entropy","SED","EC"),"Sedation minus eyes open, O1 normalized spectral entropy":pair(d,"O1_entropy","SED","EO")}


if __name__ == "__main__":
    run(compute)

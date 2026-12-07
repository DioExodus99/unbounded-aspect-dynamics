"""Does a transition to sedation reduce overall scalp signal amplitude?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root)
    return {"Sedation minus eyes-closed O1 amplitude (microvolts SD)":pair(d,"O1_rms","SED","EC"),"Sedation minus eyes-closed F3 amplitude (microvolts SD)":pair(d,"F3_rms","SED","EC")}


if __name__ == "__main__":
    run(compute)

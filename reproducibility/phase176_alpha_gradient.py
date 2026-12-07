"""Does the spatial distribution of alpha change with sedation?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root);d["gradient"]=d.F3_alpha-d.O1_alpha
    return {"Sedation minus awake change in frontal-minus-occipital alpha fraction":pair(d,"gradient","SED","EC"),"Same gradient with open versus closed eyes":pair(d,"gradient","EO","EC")}


if __name__ == "__main__":
    run(compute)

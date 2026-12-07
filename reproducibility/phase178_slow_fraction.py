"""Does slow activity change while the overall amplitude remains free to vary?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root)
    return {"Sedation minus eyes closed, C3 slow fraction":pair(d,"C3_slow","SED","EC"),"Sedation minus eyes closed, F3 slow fraction":pair(d,"F3_slow","SED","EC")}


if __name__ == "__main__":
    run(compute)

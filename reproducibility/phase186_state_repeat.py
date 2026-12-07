"""Can an EEG feature vary within the same person and recorded state?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root).query("state=='SED'")
    g=d.groupby("person").O1_alpha
    r=(g.max()-g.min())[g.size()>=2]
    return {"Within-person range of O1 alpha fractions across sedation runs":mean(r),"People with repeated runs":len(r)}


if __name__ == "__main__":
    run(compute)

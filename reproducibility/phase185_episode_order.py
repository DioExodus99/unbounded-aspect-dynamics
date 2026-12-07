"""Can the order of sedation episodes alter a proposed marker?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root).query("state=='SED'")
    p=d.pivot(index="person",columns="run",values="O1_entropy")
    return {"Third minus first run, O1 spectral entropy":mean(p[3]-p[1]),"People with any archived sedation run":d.person.nunique(),"With both first and third runs":int(p[[1,3]].dropna().shape[0])}


if __name__ == "__main__":
    run(compute)

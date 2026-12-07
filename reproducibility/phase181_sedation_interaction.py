"""Is the state interaction reproducible in new participants?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root);scores=state_cv(d,["O1_alpha","F3_alpha"],products=[("O1_alpha","F3_alpha")])
    return {"Additive Brier loss":mean(scores.base),"Product-model Brier loss":mean(scores.extra),"Gain from product beyond both main effects":mean(scores.gain)}


if __name__ == "__main__":
    run(compute)

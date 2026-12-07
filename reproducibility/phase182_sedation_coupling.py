"""Does measured timing improve an additive power model?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root);d["alignment"]=d.envelope-d.null_envelope
    r=state_cv(d,["O1_alpha","F3_alpha"],["alignment"])
    return {"Held-out gain from actual envelope alignment":mean(r.gain),"People with improvement":int(r.gain.gt(0).sum())}


if __name__ == "__main__":
    run(compute)

"""Does temporal coupling help once eye activity is available?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root);d["alignment"]=d.envelope-d.null_envelope
    r=state_cv(d,["O1_alpha","F3_alpha","VEOG_slow","HEOG_alpha"],["alignment"])
    return {"Gain from temporal alignment after eye-channel adjustment":mean(r.gain)}


if __name__ == "__main__":
    run(compute)

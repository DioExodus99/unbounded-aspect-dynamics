"""Can one brain statistic explain both recorded state and subsequent recollection."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    from phase311_state_motif_gain import compute as state
    from phase323_dream_joint_prediction import compute as recall
    a=state(root)["Paired Brier improvement"]["estimate"];b=recall(root)
    return {"State held-out motif gain":a,"Zhang detailed-recall motif gain":b["zhang held-out Brier gain from relative motif timing"]["estimate"],"Oudiette detailed-recall motif gain":b["oudiette held-out Brier gain from relative motif timing"]["estimate"]}


if __name__ == "__main__":
    run(compute)

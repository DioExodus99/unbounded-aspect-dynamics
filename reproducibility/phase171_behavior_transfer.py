"""Does behavioral nonadditivity travel to a different experiment?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    out={}
    for a,b in [("motion","energy"),("energy","motion")]:
        tr=data(root,a);te=data(root,b)
        loss=model_loss(tr,te,False)-model_loss(tr,te,True)
        out[a+" to "+b+", held-out Brier gain"]=mean(te.assign(gain=loss).groupby("person").gain.mean())
    return out


if __name__ == "__main__":
    run(compute)

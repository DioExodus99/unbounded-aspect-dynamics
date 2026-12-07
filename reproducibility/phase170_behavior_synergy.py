"""Does a confidence-by-time interaction predict accuracy in new people?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"motion");v=[]
    for who,te in d.groupby("person"):
        tr=d[d.person!=who]
        v.append((model_loss(tr,te,False)-model_loss(tr,te,True)).mean())
    return {"Held-out Brier improvement from adding the interaction":mean(v)}


if __name__ == "__main__":
    run(compute)

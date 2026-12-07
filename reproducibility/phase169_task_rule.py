"""Does the form of the category rule change metacognitive discrimination?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"category")
    p=d.groupby(["person","Task"])[["confidence","correct"]].apply(lambda g:roc_auc_score(g.correct,g.confidence)).unstack()
    return {"Task B minus task A confidence AUC":mean(p['B']-p['A']),"Task A AUC":mean(p['A']),"Task B AUC":mean(p['B'])}


if __name__ == "__main__":
    run(compute)

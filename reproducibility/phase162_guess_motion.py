"""Is a reported guess equivalent to a random decision?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"motion").query("confidence==0")
    return {"Accuracy in the lowest category explicitly labeled guess":mean(d.groupby("person").correct.mean()),"Uniform binary benchmark":.5,"Trials":len(d)}


if __name__ == "__main__":
    run(compute)

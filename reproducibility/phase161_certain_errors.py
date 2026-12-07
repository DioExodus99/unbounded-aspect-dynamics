"""Can a person be certain and mistaken about motion?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"motion").query("confidence==1")
    return {"Error fraction at maximum confidence":mean((1-d.correct).groupby(d.person).mean()),"Certain but incorrect trials":int((1-d.correct).sum()),"Maximum-confidence trials":len(d)}


if __name__ == "__main__":
    run(compute)

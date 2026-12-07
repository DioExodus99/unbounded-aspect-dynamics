"""Can confidence change while the recorded physical difficulty and choice accuracy stay fixed?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"category");c=d.groupby(["person","Task","Difficulty","correct"]).confidence.agg(["nunique","size"])
    c=c[c["size"]>=10]
    return {"Fraction of eligible cells using multiple confidence ratings":mean(c["nunique"].gt(1).groupby(level=0).mean()),"Eligible person-task-difficulty-accuracy cells":len(c)}


if __name__ == "__main__":
    run(compute)

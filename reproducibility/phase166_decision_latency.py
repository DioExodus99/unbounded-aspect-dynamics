"""Does elapsed decision time contain information within a confidence level?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"motion");g=d.groupby(["person","Confidence"]).logrt
    d["fast"]=d.logrt<g.transform("median")
    c=d.groupby(["person","Confidence","fast"]).correct.mean().unstack().dropna()
    return {"Fast minus slower accuracy at the same confidence":mean((c[True]-c[False]).groupby(level=0).mean())}


if __name__ == "__main__":
    run(compute)

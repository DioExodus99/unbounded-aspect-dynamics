"""Does strong physical evidence guarantee high confidence?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"energy")
    d["level"]=d.Ease.abs().groupby(d.person).rank(pct=True)
    hi=d[d.level>=.75];lo=d[d.level<=.25]
    a=hi.groupby("person").confidence.mean()-lo.groupby("person").confidence.mean()
    return {"High-minus-low physical difference, confidence range units":mean(a),"Fraction at or below half confidence among high-evidence trials":mean(hi.confidence.le(.5).groupby(hi.person).mean())}


if __name__ == "__main__":
    run(compute)

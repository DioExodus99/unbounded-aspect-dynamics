"""Does certainty reliably rank this observer’s correct choices above errors?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    out={}
    for study in ("motion","energy","category"):
        d=data(root,study)
        out[study+" within-person confidence AUC"]=mean([roc_auc_score(g.correct,g.confidence) for _,g in d.groupby("person") if g.correct.nunique()==2])
    return out


if __name__ == "__main__":
    run(compute)

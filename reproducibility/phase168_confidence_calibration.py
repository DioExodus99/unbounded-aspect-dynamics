"""Can a single numerical confidence rating be read as a calibrated probability?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    out={}
    for study in ("motion","energy","category"):
        d=data(root,study)
        # An explicit candidate scale transform, not an instruction given to participants.
        candidate=.5+.5*d.confidence
        out[study+" predicted minus observed correct fraction"]=mean((candidate-d.correct).groupby(d.person).mean())
    return out


if __name__ == "__main__":
    run(compute)

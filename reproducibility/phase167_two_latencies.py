"""Does taking longer to state confidence mean the same as taking longer to decide?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"motion").dropna(subset=["RT_conf"])
    return {"Within-person rank correlation between decision and rating times":mean([g.RT_dec.corr(g.RT_conf,method="spearman") for _,g in d.groupby("person")]),
            "Rating time minus decision time, seconds":mean((d.RT_conf-d.RT_dec).groupby(d.person).mean())}


if __name__ == "__main__":
    run(compute)

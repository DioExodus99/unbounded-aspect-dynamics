"""Can correct discrimination and informative confidence dissociate mathematically?."""
import numpy as np
from sklearn.metrics import roc_auc_score
from perspective_stats import mean
from action_confidence import data,model_loss
from perspective_stats import run


def compute(root):
    d=data(root,"motion");rng=np.random.default_rng(172);a=[];b=[]
    for _,g in d.groupby("person"):
        a.append(roc_auc_score(g.correct,g.confidence))
        b.append(np.mean([roc_auc_score(g.correct,rng.permutation(g.confidence)) for j in range(50)]))
    return {"Observed confidence AUC":mean(a),"AUC after shuffling ratings within person":mean(b),"Original and shuffled decision accuracy":mean(d.groupby("person").correct.mean())}


if __name__ == "__main__":
    run(compute)

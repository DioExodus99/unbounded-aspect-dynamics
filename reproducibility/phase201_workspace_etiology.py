"""Does the spatial pattern generalize from anesthesia to chronic brain injury?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    a=sheet(root,4,0);b=sheet(root,4,2);use=(a!=0)&(b!=0)
    return {"Anesthesia vs clinical map rank correlation":float(spearmanr(a,b).statistic),"Common nonzero regions":int(use.sum()),"Same sign among common regions":float((np.sign(a[use])==np.sign(b[use])).mean())}


if __name__ == "__main__":
    run(compute)

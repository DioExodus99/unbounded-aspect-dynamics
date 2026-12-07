"""Do the pre-anesthesia and recovery comparisons point to similar regions?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    a=sheet(root,4,0);b=sheet(root,4,1);used=(a!=0)&(b!=0)
    return {"Spearman correlation between regional maps":float(spearmanr(a,b).statistic),"Parcels nonzero in both":int(used.sum()),"Same sign among those parcels":float(np.mean(np.sign(a[used])==np.sign(b[used])))}


if __name__ == "__main__":
    run(compute)

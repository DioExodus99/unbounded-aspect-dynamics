"""Does choosing a stricter threshold preserve the same regional result?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    a=sheet(root,4,3);b=sheet(root,4,6);c=sheet(root,4,7)
    return {"Original nonzero regions":int((a!=0).sum()),"Stricter intensity criterion":int((b!=0).sum()),"Extent criterion":int((c!=0).sum()),
            "Original vs stricter support Jaccard":overlap(a!=0,b!=0),"Original vs extent support Jaccard":overlap(a!=0,c!=0)}


if __name__ == "__main__":
    run(compute)

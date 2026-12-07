"""Do synergistic and redundant interactions rank the same brain connections highly?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    s=edges(sheet(root,2,1));r=edges(sheet(root,2,2))
    return {"Undirected off-diagonal region pairs":len(s),"Spearman correlation, synergy vs redundancy across edges":float(spearmanr(s,r).statistic),"Overlap of top deciles (Jaccard)":overlap(s>=np.quantile(s,.9),r>=np.quantile(r,.9))}


if __name__ == "__main__":
    run(compute)

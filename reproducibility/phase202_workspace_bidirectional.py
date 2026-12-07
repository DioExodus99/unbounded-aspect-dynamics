"""Does every shared change in integrated information go in the same direction?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    down=edges(sheet(root,5,0));up=edges(sheet(root,5,1))
    return {"Shared decreases, undirected edges":int((down<0).sum()),"Shared increases, undirected edges":int((up>0).sum()),"All potential edges":len(down),"Selected fraction":float(((down!=0)|(up!=0)).mean())}


if __name__ == "__main__":
    run(compute)

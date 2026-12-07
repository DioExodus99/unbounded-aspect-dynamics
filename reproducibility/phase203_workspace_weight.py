"""Is the net direction explained by connection count or by the weights?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    down=edges(sheet(root,5,0));up=edges(sheet(root,5,1))
    return {"Sum of signed decrease scores":float(down.sum()),"Sum of signed increase scores":float(up.sum()),"Difference after combining signed scores":float(down.sum()+up.sum()),"Published rounded net":-25.37}


if __name__ == "__main__":
    run(compute)

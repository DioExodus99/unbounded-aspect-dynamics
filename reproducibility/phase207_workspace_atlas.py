"""Does changing the spatial scale preserve both directions of change?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    out={}
    for name,a in [("454-region",sheet(root,4,3)),("232-region",sheet(root,4,5))]:
        out[name+" negative parcels"]=int((a<0).sum());out[name+" positive parcels"]=int((a>0).sum())
        out[name+" selected fraction"]=float((a!=0).mean())
    return out


if __name__ == "__main__":
    run(compute)

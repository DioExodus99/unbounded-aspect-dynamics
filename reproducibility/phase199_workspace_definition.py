"""Can the published cortical workspace be recovered from strength ranks?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    s=sheet(root,2,1);r=sheet(root,2,2);given=sheet(root,2,0)!=0
    ds=rankdata(s.sum(1)-s.diagonal())-rankdata(r.sum(1)-r.diagonal())
    derived=ds[:len(given)]>0
    return {"Cortical parcels in released role map":len(given),"Nonzero author-labeled cortical parcels":int(given.sum()),"Positive strength-rank difference, cortical rows":int(derived.sum()),
            "Agreement fraction":float((given==derived).mean()),"Jaccard of workspace membership":overlap(given,derived)}


if __name__ == "__main__":
    run(compute)

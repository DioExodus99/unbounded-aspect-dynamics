"""Do the shared decreases concentrate in the independently mapped cortical workspace?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    w=sheet(root,2,0)!=0
    out={"Fraction of all cortical parcels in workspace":float(w.mean())}
    for k,name in [(0,"decrease"),(1,"increase")]:
        a=sheet(root,5,k)
        endpoint=np.where(np.any(a!=0,axis=1))[0]
        cortical=endpoint[endpoint<len(w)]
        out[name+" unique endpoints"]=len(endpoint)
        out[name+" cortical endpoints in workspace"]=int(w[cortical].sum())
        out[name+" cortical endpoints examined"]=len(cortical)
    return out


if __name__ == "__main__":
    run(compute)

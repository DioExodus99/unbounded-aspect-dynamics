"""What sample precision did the matched flash sessions achieve."""
import numpy as np
from scipy.stats import t
from timing_behavior import flashes,flash_rate
from perspective_stats import run


def compute(root):
    v=flashes(root);ids=v.groupby("person").setting.nunique();d=v[v.person.isin(ids[ids==2].index)]
    spans=[]
    for _,g in d.groupby("setting"):
        spans.append(flash_rate(g,"Fission",g.offset.abs()==.1)-flash_rate(g,"Fission",g.offset.abs()==.4))
    x=(spans[0]+spans[1])/2;n=len(x);sd=x.std(ddof=1)
    out={"Paired people":n,"SD of individual two-session timing contrasts":float(sd),"Approximate t-interval half-width at observed n":float(t.ppf(.975,n-1)*sd/np.sqrt(n))}
    for margin in (.10,.05):
        out[f"Planning people for half-width {margin}, plug-in SD"]=next(k for k in range(2,10000) if t.ppf(.975,k-1)*sd/np.sqrt(k)<=margin)
    return out


if __name__ == "__main__":
    run(compute)

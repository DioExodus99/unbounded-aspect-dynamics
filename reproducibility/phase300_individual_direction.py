"""How often does the timing contrast point the same way across the two sessions."""
import numpy as np
from scipy.stats import spearmanr
from timing_behavior import flashes,flash_rate,mean
from perspective_stats import run


def compute(root):
    v=flashes(root)
    ids=v.groupby("person").setting.nunique()
    d=v[v.person.isin(ids[ids==2].index)]
    out={}
    for name in ("Fission","Fusion"):
        spans=[]
        for setting,g in d.groupby("setting"):
            spans.append(flash_rate(g,name,g.offset.abs()==.1)-flash_rate(g,name,g.offset.abs()==.4))
        a,b=spans
        out[name+" strictly positive timing effects in both settings"]=int(((a>0)&(b>0)).sum())
        out[name+" different signs, excluding zeros"]=int((a*b<0).sum())
    out["Eligible paired people"]=d.person.nunique()
    return out


if __name__ == "__main__":
    run(compute)

"""Can one setting predict a listener’s entire response curve in another."""
import numpy as np
from scipy.stats import spearmanr
from timing_behavior import flashes,flash_rate,mean
from perspective_stats import run


def compute(root):
    v=flashes(root)
    ids=v.groupby("person").setting.nunique()
    d=v[v.person.isin(ids[ids==2].index)]
    s=d[d.condition=="Fission"].pivot(index=["person","offset"],columns="setting",values="rate").reset_index()
    gains=[]
    for who,g in s.groupby("person"):
        tr=s[s.person!=who];pop=g.offset.map(tr.groupby("offset").online.mean())
        gains.append(float(np.mean((g.online-pop)**2-(g.online-g.lab)**2)))
    return {"Mean squared-rate gain using own lab curve over other observers’ online mean":mean(gains),"People improved by own curve":int(np.sum(np.array(gains)>0))}


if __name__ == "__main__":
    run(compute)

"""Does it matter which sense leads the flash-count illusion."""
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
        a=flash_rate(d,name,d.offset==.1);b=flash_rate(d,name,d.offset==-.1)
        out[name+" visual-leading minus auditory-leading illusion at 100 ms"]=mean(a-b)
    return out


if __name__ == "__main__":
    run(compute)

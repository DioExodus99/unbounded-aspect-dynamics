"""Which travels farther between laboratories, local patterns or their timing relationship."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for label,base,add in [("local",BASE,["back_perm","front_perm"]),("joint",BASE+["back_perm","front_perm"],["aligned_excess"])]:
        for direction,r in transfer(d,base,add).items():
            out[direction+", "+label+" added gain"]=mean(r.gain)
    return out


if __name__ == "__main__":
    run(compute)

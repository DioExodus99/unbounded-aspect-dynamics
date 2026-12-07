"""Can switching between the measured unimodal response rates explain the combined rate?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        av=rates(d,"AV","ga");vis=rates(d,"V","ga");aud=rates(d,"A","ba")
        upper=np.maximum(vis,aud)
        out[f"Talker {e} mean AV minus estimated mixture upper bound"]=mean(av-upper)
        out[f"Talker {e} listeners above estimated upper bound"]=int((av>upper).sum())
        out[f"Talker {e} eligible listeners"]=len(av)
    return out


if __name__ == "__main__":
    run(compute)

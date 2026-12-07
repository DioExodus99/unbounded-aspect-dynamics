"""Does every listener always give the same answer to the classic pairing?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        v=rates(d,"AV","ga")
        out[f"Talker {e} minimum individual target fraction"]=float(v.min())
        out[f"Talker {e} maximum individual target fraction"]=float(v.max())
        out[f"Talker {e} listeners with both target and non-target responses"]=int(((v>0)&(v<1)).sum())
        out[f"Talker {e} listeners examined"]=len(v)
    return out


if __name__ == "__main__":
    run(compute)

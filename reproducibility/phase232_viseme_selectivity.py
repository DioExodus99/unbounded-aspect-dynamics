"""Does the identity of the visible syllable matter beyond the presence of a face?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        for v in ("da","ga","la","sa"):
            out[f"Talker {e} d/t/th with visible {v}"]=mean(rates(d,"AV",v))
        out[f"Talker {e} paired da-minus-la visual contrast"]=mean(rates(d,"AV","da")-rates(d,"AV","la"))
    return out


if __name__ == "__main__":
    run(compute)

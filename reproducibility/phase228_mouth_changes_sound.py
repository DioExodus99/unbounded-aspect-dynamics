"""Can changing only the visible syllable change what listeners say they heard?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        ga=rates(d,"AV","ga");ba=rates(d,"AV","ba")
        out[f"Talker {e} listeners"]=d.person.nunique()
        out[f"Talker {e} scored trials across all conditions"]=len(d)
        out[f"Talker {e} d/t/th with ga mouth"]=mean(ga)
        out[f"Talker {e} d/t/th with ba mouth"]=mean(ba)
        out[f"Talker {e} paired difference"]=mean(ga-ba)
    return out


if __name__ == "__main__":
    run(compute)

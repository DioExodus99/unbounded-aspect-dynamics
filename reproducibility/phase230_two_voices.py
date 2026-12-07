"""Does a competing voice alter identification without a speaking face?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        bb=rates(d,"A","ba",("b","p"));bg=rates(d,"A","ga",("b","p"))
        out[f"Talker {e} b/p for two ba voices"]=mean(bb)
        out[f"Talker {e} b/p for superimposed ba and ga"]=mean(bg)
        out[f"Talker {e} paired difference, two ba minus ba+ga"]=mean(bb-bg)
    return out


if __name__ == "__main__":
    run(compute)

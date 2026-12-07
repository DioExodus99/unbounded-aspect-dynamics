"""Can a third-syllable response appear when the video is silent?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        vis=rates(d,"V","ga");correct=rates(d,"V","ga",("g","k"))
        out[f"Talker {e} silent ga classified d/t/th"]=mean(vis)
        out[f"Talker {e} silent ga classified g/k"]=mean(correct)
        out[f"Talker {e} listeners giving at least one silent d/t/th"]=int((vis>0).sum())
    return out


if __name__ == "__main__":
    run(compute)

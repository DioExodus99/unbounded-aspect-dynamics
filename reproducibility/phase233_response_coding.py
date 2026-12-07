"""Does stricter scoring erase the shift in reported syllable?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        for lab,codes in [("d only",("d",)),("t or th",("t","th"))]:
            out[f"Talker {e} ga-minus-ba, {lab}"]=mean(rates(d,"AV","ga",codes)-rates(d,"AV","ba",codes))
    return out


if __name__ == "__main__":
    run(compute)

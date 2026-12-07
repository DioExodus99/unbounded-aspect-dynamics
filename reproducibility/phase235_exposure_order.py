"""Does the visual effect require late exposure to the task?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        first=rates(d,"AV","ga",block="2.1")-rates(d,"AV","ba",block="2.1")
        last="2.5" if e==1 else "2.4"
        end=rates(d,"AV","ga",block=last)-rates(d,"AV","ba",block=last)
        out[f"Talker {e} first mixed block, ga-minus-ba"]=mean(first)
        out[f"Talker {e} last mixed block, ga-minus-ba"]=mean(end)
        out[f"Talker {e} change in visual effect, paired eligible listeners"]=mean(end-first)
    return out


if __name__ == "__main__":
    run(compute)

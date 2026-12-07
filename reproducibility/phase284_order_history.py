"""Does the previous stimulus order influence the next judgment at matched current input."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,1).dropna(subset=["prev_lag"])
    effect=matched(d,d.prev_lag>0)
    return {"Previous vision-first minus audio-first effect on current vision-first reports":mean(effect)}


if __name__ == "__main__":
    run(compute)

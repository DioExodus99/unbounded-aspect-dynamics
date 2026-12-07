"""Does the previous beep order also affect the reported motion percept."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,3).dropna(subset=["prev_lag"]);d=d[d.prev_lag!=0]
    return {"Previous-order difference, matched bounce-report probability":mean(matched(d,d.prev_lag>0))}


if __name__ == "__main__":
    run(compute)

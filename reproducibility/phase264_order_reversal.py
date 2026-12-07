"""Can observers report the order even when event polarity changes."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"order")
    out={}
    for label,m in [("matched",d.gain1==d.gain2),("opposed",d.gain1!=d.gain2)]:
        out[label+" positive minus negative extreme, response-code-1 rate"]=mean(by_person(d,m&(d.lag>.39))-by_person(d,m&(d.lag<-.39)))
    return out


if __name__ == "__main__":
    run(compute)

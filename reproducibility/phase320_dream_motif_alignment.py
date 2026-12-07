"""Does coordinated front-to-back motif timing track recalled content."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for name,g in d.groupby("study"):
        out[name+" raw motif information contrast (bits)"]=mean(report_diff(g,"motif_information"))
        out[name+" shift-corrected contrast (bits)"]=mean(report_diff(g,"aligned_excess"))
    return out


if __name__ == "__main__":
    run(compute)

"""Can posterior phrase novelty distinguish recall after matching person and sleep stage."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for name,g in d.groupby("study"):
        out[name+" observed phrase-count contrast"]=mean(report_diff(g,"back_phrases"))
        out[name+" contrast beyond Fourier surrogate"]=mean(report_diff(g,"back_excess"))
    return out


if __name__ == "__main__":
    run(compute)

"""Is posterior temporal disorder higher before a detailed dream report."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for study,g in d.groupby("study"):
        out[study+" detailed minus other, matched posterior ordinal entropy"]=mean(report_diff(g,"back_perm"))
    return out


if __name__ == "__main__":
    run(compute)

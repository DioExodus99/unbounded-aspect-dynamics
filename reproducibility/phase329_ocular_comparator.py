"""Do eye signals show the same kind of recall association as the scalp."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for name,g in d.groupby("study"):
        eye=report_diff(g,"eye_perm");back=report_diff(g,"back_perm")
        out[name+" ocular report contrast"]=mean(eye)
        out[name+" posterior minus ocular report contrasts"]=mean(back-eye)
    return out


if __name__ == "__main__":
    run(compute)

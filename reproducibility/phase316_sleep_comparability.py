"""Can the waveform collection support a within-person test at fixed sleep stage."""
import numpy as np
import pandas as pd
from timing_neural import dream,eeg,report_diff,loo,transfer,scores,BASE,mean
from perspective_stats import run


def compute(root):
    d=dream(root)
    out={}
    for study,g in d.groupby("study"):
        cells=g.groupby(["person","stage"]).y.nunique()
        eligible=cells[cells==2].index
        out[study+" labeled EEG recordings"]=len(g)
        out[study+" matched person-stage cells"]=len(eligible)
        out[study+" people with a within-stage report contrast"]=eligible.get_level_values("person").nunique()
    return out


if __name__ == "__main__":
    run(compute)

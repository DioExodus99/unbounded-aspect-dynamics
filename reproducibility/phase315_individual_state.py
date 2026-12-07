"""How often does the state-related entropy change run in the same direction across people."""
import numpy as np
from scipy.stats import spearmanr
from timing_neural import eeg,pair,state_cv,mean
from perspective_stats import run


def compute(root):
    d=eeg(root,"sed")
    p=d.groupby(["person","state"]).back_perm.mean().unstack();change=p.SED-p.EC
    return {"People with lower entropy in sedation":int((change<0).sum()),"People with higher entropy in sedation":int((change>0).sum()),"Worst and best change span":float(change.max()-change.min()),"Eligible people":len(change)}


if __name__ == "__main__":
    run(compute)

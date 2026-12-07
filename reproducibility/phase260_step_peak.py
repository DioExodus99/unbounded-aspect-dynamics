"""Is the most frequently experienced synchrony at the physical zero."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"same")
    curves=d.groupby(["person","lag"]).answer.mean().unstack()
    centres=np.array([r.index[r.eq(r.max())].to_numpy().mean() for _,r in curves.iterrows()])
    return {"Mean empirical peak lag (ms), ties averaged":mean(1000*centres),"Observers with zero among empirical maxima":int((curves[0]==curves.max(axis=1)).sum())}


if __name__ == "__main__":
    run(compute)

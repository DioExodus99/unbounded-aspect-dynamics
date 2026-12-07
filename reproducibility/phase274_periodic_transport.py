"""Does the recurring phase pattern depend on which observer supplies the curve."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"pulse")
    diff=[]
    for who,g in d.groupby("person"):
        tr=d[d.person!=who];curve=tr.groupby("lag").answer.mean()
        truth=g.answer.to_numpy();matched=g.lag.map(curve).to_numpy();baseline=tr.answer.mean()
        diff.append(np.mean((truth-baseline)**2-(truth-matched)**2))
    return {"Held-out phase curve gain over constant rate":mean(diff),"Smallest observer-specific gain":float(min(diff))}


if __name__ == "__main__":
    run(compute)

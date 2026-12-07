"""How much response information survives after folding the phase circle in half."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"pulse")
    from sklearn.metrics import mutual_info_score
    results=[]
    for _,g in d.groupby("person"):
        level=np.rint(g.lag*40/(2*np.pi)).astype(int)%40
        full=mutual_info_score(level,g.answer)/np.log(2)
        folded=mutual_info_score(level%20,g.answer)/np.log(2)
        results.append([full,folded,full-folded])
    a,b,c=np.array(results).T
    return {"Full phase-label information (bits)":mean(a),"Half-cycle-folded information (bits)":mean(b),"Loss under folding (bits)":mean(c)}


if __name__ == "__main__":
    run(compute)

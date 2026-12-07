"""Is zero-lag timing sensitivity repeatable within the step experiment."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"same")
    v=d.copy()
    v["rep"]=v.groupby(["person","lag","Condition"],sort=False).cumcount()%2
    effects=[]
    for _,g in v.groupby("rep"):
        effects.append(by_person(g,g.lag==0)-by_person(g,g.lag.abs()>.39))
    return {"Rank correlation across alternating within-cell repeats":float(spearmanr(*effects).statistic),"Mean absolute split discrepancy":mean(abs(effects[1]-effects[0]))}


if __name__ == "__main__":
    run(compute)

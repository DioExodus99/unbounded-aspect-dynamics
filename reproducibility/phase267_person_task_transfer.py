"""Do people with steeper order judgments also have sharper synchrony judgments."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"order")
    s=records(root,"same")
    order=by_person(d,(d.lag>.10)&(d.lag<.18))-by_person(d,(d.lag<-.10)&(d.lag>-.18))
    sync=by_person(s,s.lag==0)-by_person(s,(s.lag.abs()>.10)&(s.lag.abs()<.18))
    return {"Observers with both tasks":len(order),"Across-person rank correlation of the two finite contrasts":float(spearmanr(order,sync).statistic)}


if __name__ == "__main__":
    run(compute)

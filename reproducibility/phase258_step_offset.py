"""Can a physical offset change a simultaneity report with the two events retained."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"same")
    zero=by_person(d,d.lag==0);far=by_person(d,d.lag.abs()>.39)
    return {"Observers":d.person.nunique(),"Scored trials":len(d),"Synchronous report at zero":mean(zero),"At either 400 ms offset":mean(far),"Paired zero minus far":mean(zero-far)}


if __name__ == "__main__":
    run(compute)

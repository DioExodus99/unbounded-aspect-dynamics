"""Which timing experiment could distinguish joint action from an ordinary local effect?."""
import numpy as np
from perspective_stats import run


def compute(root):
    # Four cells: neither, first only, second only, both; rates are illustrative.
    baseline=np.array([.30,.35,.35,.40]);specific=baseline.copy();specific[-1]+=.15
    def interaction(p):return p[3]-p[2]-p[1]+p[0]
    return {"Matched-time specific model, report contrast":float(interaction(specific)),"Offset-time specific model, report contrast":float(interaction(baseline)),"Predicted difference between contrasts":float(interaction(specific)-interaction(baseline)),"Additive control difference between contrasts":float(interaction(baseline)-interaction(baseline))}


if __name__ == "__main__":
    run(compute)

"""Does the choice of integration measure change the scientific answer?."""
import numpy as np
from scipy.stats import rankdata,spearmanr
from action_workspace import sheet,edges,overlap
from perspective_stats import run


def compute(root):
    a=sheet(root,4,3);b=sheet(root,4,4)
    return {**{f"{label} negative regions":int((v<0).sum()) for label,v in [("Revised Phi",a),("Original whole-minus-sum Phi",b)]},
            **{f"{label} positive regions":int((v>0).sum()) for label,v in [("Revised Phi",a),("Original whole-minus-sum Phi",b)]}}


if __name__ == "__main__":
    run(compute)

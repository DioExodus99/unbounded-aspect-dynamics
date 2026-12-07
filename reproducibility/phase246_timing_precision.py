"""How precise would the proposed timing contrast need to be?."""
import math
from scipy.stats import norm
from perspective_stats import run


def compute(root):
    # Eight cells, independent binary illustrations, common number of trials per cell.
    varsum=sum(p*(1-p) for p in (.30,.35,.35,.55,.30,.35,.35,.40))
    out={"Variance coefficient for the eight-cell difference":varsum}
    for n in (50,200,800):
        se=math.sqrt(varsum/n)
        out[f"Illustrative 95% half-width at {n} independent trials per cell"]=norm.ppf(.975)*se
    out["Independent trials per cell for expected half-width <=0.075"]=math.ceil(norm.ppf(.975)**2*varsum/.075**2)
    return out


if __name__ == "__main__":
    run(compute)

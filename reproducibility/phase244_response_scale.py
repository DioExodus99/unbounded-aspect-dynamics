"""Can a probability interaction in reports arise from an additive internal mechanism?."""
import math
from perspective_stats import run


def compute(root):
    p=[1/(1+math.exp(-v)) for v in (-3,-2,-2,-1)]
    logit=[math.log(x/(1-x)) for x in p]
    def delta(x):return x[3]-x[2]-x[1]+x[0]
    return {"Additive log-odds interaction":delta(logit),"Reported probability interaction":delta(p),"Baseline target probability":p[0],"Both-input target probability":p[3]}


if __name__ == "__main__":
    run(compute)

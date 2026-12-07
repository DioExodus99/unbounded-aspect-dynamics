"""When do a process theory and a no-extra-property account make identical predictions?."""
import math
from perspective_stats import run


def compute(root):
    # Each candidate assigns the same illustrative report probabilities in two conditions.
    predictions=[(.25,.65),(.25,.65),(.25,.65)]
    counts=[(3,12),(8,12)]
    def loglik(prob):
        return sum(k*math.log(p)+(n-k)*math.log1p(-p) for p,(k,n) in zip(prob,counts))
    values=[loglik(x) for x in predictions]
    return {"Specified observational models":len(values),"Range of illustrative log likelihoods":max(values)-min(values),"Simple-model likelihood ratio for identical predictions":math.exp(values[1]-values[0])}


if __name__ == "__main__":
    run(compute)

"""Does a timing curve learned in one lab predict synchrony judgments in another."""
from timing_transport import cohorts,evaluate,mean
from perspective_stats import run


def compute(root):
    a,b,_=cohorts(root);out={}
    for name,tr,te in [("step to field",a,b),("field to step",b,a)]:
        r=evaluate(tr,te)
        out[name+" held-out Brier gain over source base rate"]=mean(r.gain)
        out[name+" signed probability bias"]=mean(r.bias)
    return out


if __name__ == "__main__":
    run(compute)

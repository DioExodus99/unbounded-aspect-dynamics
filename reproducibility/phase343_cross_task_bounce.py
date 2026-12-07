"""Can a synchrony curve predict a different reported percept without refitting."""
from timing_transport import cohorts,evaluate,mean
from perspective_stats import run


def compute(root):
    a,b,c=cohorts(root);out={}
    for name,tr in [("step synchrony",a),("field synchrony",b)]:
        r=evaluate(tr,c)
        out[name+" to bounce, Brier gain over source base rate"]=mean(r.gain)
        out[name+" to bounce, overprediction in probability"]=mean(r.bias)
    return out


if __name__ == "__main__":
    run(compute)

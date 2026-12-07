"""Which sense of synergy could explain a perspective?."""
from itertools import product
from math import log2
from perspective_stats import run


def compute(root):
    pairs=list(product((0,1),repeat=2))
    a=[p[0] for p in pairs]; b=[p[1] for p in pairs]; y=[u^v for u,v in pairs]
    def uncertainty(labels):
        return -sum((labels.count(v)/len(labels))*log2(labels.count(v)/len(labels)) for v in set(labels))
    def gain(x):
        return uncertainty(y)-sum(x.count(k)/len(x)*uncertainty([v for k0,v in zip(x,y) if k0==k]) for k in set(x))
    return {"Information from A (bits)":gain(a),"Information from B (bits)":gain(b),"Information from A and B (bits)":gain(pairs),
            "Information lost by discarding the pairing (bits)":gain(pairs)-gain(a)-gain(b)}


if __name__ == "__main__":
    run(compute)

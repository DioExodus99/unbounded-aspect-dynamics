"""Does the lasting change occur equally often for two exposure tokens."""
from timing_learning import tables
from perspective_stats import run


def compute(root):
    v=tables(root)
    out={}
    for name,i in [("S1",5),("S2",21)]:
        a=v[i].set_index("mcg_factor")
        out[name+" participants classified as fusion perceivers"]=int(a.at["FusPerceiver","fir_n"])
        out[name+" fraction of all participants with a later target response"]=float(a.fir_non0.sum()/a.fir_n.sum())
    return out


if __name__ == "__main__":
    run(compute)

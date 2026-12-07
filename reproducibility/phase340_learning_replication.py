"""Did recalibration recur with new listeners and a new syllable pair."""
from timing_learning import tables
from perspective_stats import run


def compute(root):
    v=tables(root)
    out={}
    for name,i in [("Original pairing, new participants",30),("Alternative pa/ka pairing",31)]:
        s=v[i].set_index("day_type").fusion_pct
        out[name+" pre-to-post auditory-only change in fusion perceivers (points)"]=float(s.post-s.pre)
    out["Independent replication participants"]=int(v[26].Freq.sum())
    return out


if __name__ == "__main__":
    run(compute)

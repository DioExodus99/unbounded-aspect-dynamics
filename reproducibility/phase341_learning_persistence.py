"""How representative are the responses that persisted for roughly a year."""
from timing_learning import tables
from perspective_stats import run


def compute(root):
    v=tables(root)
    long=v[9];follow=v[8].set_index(v[8].columns[0])
    n=int(long.fusion_pct_n.max())
    return {"People classified as long-term persistent responders":n,"Fusion perceivers who completed follow-up":int(follow.loc["Has long term post","FusPerceiver"]),"Persistent fraction among followed fusion perceivers":n/int(follow.loc["Has long term post","FusPerceiver"]),"Largest day number in deposited long-term table":int(long.time.max()),"People contributing to last table row":int(long.sort_values("time").iloc[-1].fusion_pct_n)}


if __name__ == "__main__":
    run(compute)

"""Do changes at the two sites interact over time?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    d=dreams(root)
    out={}
    for study,g in d.groupby("study"):
        r=within(g,BASE+BANDS+["back_change","front_change"],products=[("back_change","front_change")])
        out[study+" joint-change gain"]=mean(r.gain)
    return out


if __name__ == "__main__":
    run(compute)

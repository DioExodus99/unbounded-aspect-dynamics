"""Is there a portable time-dependent interaction across both sleep laboratories?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    d=dreams(root)
    return {k+" two-change interaction gain":mean(r.gain) for k,r in across(d,BASE+BANDS+["back_change","front_change"],products=[("back_change","front_change")]).items()}


if __name__ == "__main__":
    run(compute)

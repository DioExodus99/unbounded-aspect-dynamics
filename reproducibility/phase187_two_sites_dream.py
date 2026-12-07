"""Do two locations help predict a reported experience beyond one location?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    z=dreams(root).query("study=='zhang'")
    r=within(z,BASE+["O1_late_alpha"],["Fp1_late_alpha"])
    return {"Held-out gain from a frontal alpha main effect beyond posterior alpha, stage and eye features":mean(r.gain)}


if __name__ == "__main__":
    run(compute)

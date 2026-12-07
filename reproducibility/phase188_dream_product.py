"""Does frontal-by-posterior interaction improve dream recall prediction?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    z=dreams(root).query("study=='zhang'")
    r=within(z,BASE+BANDS,products=PRODUCT)
    return {"Additive held-out Brier loss":mean(r.base),"Interaction held-out loss":mean(r.extra),"Interaction gain":mean(r.gain)}


if __name__ == "__main__":
    run(compute)

"""Does the same two-site rule work when the lab changes?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    d=dreams(root)
    return {k+" product gain":mean(r.gain) for k,r in across(d,BASE+BANDS,products=PRODUCT).items()}


if __name__ == "__main__":
    run(compute)

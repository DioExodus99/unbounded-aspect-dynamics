"""Does the relative change across regions predict anything beyond their levels?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    z=dreams(root).query("study=='zhang'")
    v=within(z,BASE+BANDS,["back_change","front_change"])
    return {"Held-out gain from adding changes over time":mean(v.gain)}


if __name__ == "__main__":
    run(compute)

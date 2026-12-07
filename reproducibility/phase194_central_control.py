"""Is an apparent interaction tied specifically to occipital and frontal sites?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    z=dreams(root).query("study=='zhang'")
    r=within(z,BASE+["O1_late_alpha","C3_late_alpha"],products=[("O1_late_alpha","C3_late_alpha")])
    return {"Central-by-occipital product gain over its own main effects":mean(r.gain)}


if __name__ == "__main__":
    run(compute)

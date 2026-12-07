"""Does success uniquely determine reported clarity?."""
import numpy as np
from perspective_mask import trials, fits
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=trials(root).query("correct==1 and pas==pas")
    return {f"Fraction of correct trials at rating {j}":mean(d.assign(hit=d.pas==j).groupby("person").hit.mean()) for j in (1,2,3,4)}


if __name__ == "__main__":
    run(compute)

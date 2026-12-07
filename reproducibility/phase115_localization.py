"""Do touch localization and ownership change equally?."""
import numpy as np
from perspective_body import hands
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    d=hands(root)
    return {"Timing effect for touch location S1":mean(d.change1),"Timing effect for ownership S3":mean(d.change3),"Location minus ownership timing effect":mean(d.change1-d.change3)}


if __name__ == "__main__":
    run(compute)

"""Do the people with the largest ownership changes also show the largest position changes?."""
import numpy as np
from perspective_body import hands
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    d=hands(root)[["change3","drift"]].dropna()
    v=d.corr(method="spearman").iloc[0,1]
    return {"Spearman correlation of ownership change with signed displacement change":float(v),"Participants":len(d)}


if __name__ == "__main__":
    run(compute)

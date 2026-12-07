"""Can shape sensitivity survive balancing a response preference?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,5).query("present and not seen")
    is_circle=d.IBshape.eq("circle");say_circle=d.response_IBshape.eq("circle")
    h=(say_circle[is_circle].sum()+.5)/(is_circle.sum()+1);f=(say_circle[~is_circle].sum()+.5)/((~is_circle).sum()+1)
    return {"Shape d-prime in non-noticers":float(norm.ppf(h)-norm.ppf(f)),"Balanced shape accuracy":balanced(d,"IBshape","shape"),"Participants":len(d)}


if __name__ == "__main__":
    run(compute)

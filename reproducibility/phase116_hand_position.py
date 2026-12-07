"""Does perceived hand position shift with touch timing?."""
import numpy as np
from perspective_body import hands
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    d=hands(root)
    return {"Signed synchronous post-minus-pre position (cm)":mean(d.PD_synchrony),"Signed asynchronous post-minus-pre position (cm)":mean(d.PD_asynchrony),"Synchronous minus asynchronous displacement (cm)":mean(d.drift)}


if __name__ == "__main__":
    run(compute)

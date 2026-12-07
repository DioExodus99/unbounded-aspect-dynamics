"""Is the ownership effect specific relative to an appearance judgment?."""
import numpy as np
from perspective_body import hands
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    d=hands(root)
    return {"Visual hallucination item S4, timing effect":mean(d.change4),"Ownership minus visual item, timing effects":mean(d.change3-d.change4)}


if __name__ == "__main__":
    run(compute)

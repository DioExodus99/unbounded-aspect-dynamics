"""Can timing change whether a visible hand feels like yours?."""
import numpy as np
from perspective_body import hands
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    d=hands(root)
    return {"Synchronous minus asynchronous ownership, rating points":mean(d.change3),"Fraction reporting stronger ownership with synchrony":mean(d.change3>0)}


if __name__ == "__main__":
    run(compute)

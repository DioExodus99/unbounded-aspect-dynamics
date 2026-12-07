"""How do reports change from light N1 to N2 sleep?."""
import numpy as np
import pandas as pd
from perspective_sleep import registry, primary
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=primary(root)
    return {"N1 minus N2, affirmative report fraction":contrast(d,"stage","any_report","N1","N2")}


if __name__ == "__main__":
    run(compute)

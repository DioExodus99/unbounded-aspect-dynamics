"""Are experiences reported more often after REM than N2 in the same people?."""
import numpy as np
import pandas as pd
from perspective_sleep import registry, primary
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=primary(root)
    return {"REM minus N2, affirmative report fraction":contrast(d,"stage","any_report","REM","N2")}


if __name__ == "__main__":
    run(compute)

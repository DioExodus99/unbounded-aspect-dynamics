"""Can people report an experience after deep non-REM sleep?."""
import numpy as np
import pandas as pd
from perspective_sleep import registry, primary
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=primary(root)
    deep=d[d.stage=="N3/NREM3/NREM4"]
    return {"N3 affirmative report rate averaged by person":mean(deep.groupby("person").any_report.mean()),
            "N3 affirmative episodes":int(deep.any_report.sum()),"N3 minus N2 within-person report fraction":contrast(d,"stage","any_report","N3/NREM3/NREM4","N2")}


if __name__ == "__main__":
    run(compute)

"""How much do ambiguous reports change the apparent prevalence?."""
import numpy as np
import pandas as pd
from perspective_sleep import registry, primary
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=registry(root)[0]
    # Original Oudiette contains explicitly missing reports mapped to "No experience" in this release.
    d=d[d.study!=2]
    p=int(d.any_report.eq(1).sum())
    u=int(d.any_report.isna().sum())
    return {"Case denominator outside set 2":len(d),"Affirmative with or without details":p,"Ambiguous or unknown":u,
            "Lower fraction if all ambiguous are negative":p/len(d),"Upper fraction if all ambiguous are affirmative":(p+u)/len(d)}


if __name__ == "__main__":
    run(compute)

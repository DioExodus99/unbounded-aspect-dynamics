"""How much does demanding remembered detail change the count?."""
import numpy as np
import pandas as pd
from perspective_sleep import registry, primary
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=primary(root)
    sets=d.loc[d.label=="Without recall","study"].unique()
    d=d[d.study.isin(sets)].copy()
    d["detail"]=d.label.eq("Experience").astype(float)
    p=d.groupby("person")[["any_report","detail"]].mean()
    return {"Studies observing the without-recall category":len(sets),"Affirmative with or without detail":mean(p.any_report),
            "Affirmative with detail":mean(p.detail),"Difference due to affirmative without recall":mean(p.any_report-p.detail)}


if __name__ == "__main__":
    run(compute)

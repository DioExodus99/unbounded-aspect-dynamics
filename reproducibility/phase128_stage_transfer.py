"""Does a stage-only rule transfer to a new sleep study?."""
import numpy as np
import pandas as pd
from perspective_sleep import registry, primary
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=primary(root)
    out=[]
    for study,te in d.groupby("study"):
        tr=d[d.study!=study]
        # Balance people within training study and stage, and balance studies across training.
        p0=tr.groupby(["study","person"]).any_report.mean().groupby(level=0).mean().mean()
        p=tr.groupby(["study","person","stage"]).any_report.mean().groupby(["study","stage"]).mean().groupby("stage").mean()
        pred=te.stage.map(p).fillna(p0)
        diff=(p0-te.any_report)**2-(pred-te.any_report)**2
        out.append(diff.groupby(te.person).mean().mean())
    return {"Study-average Brier reduction from sleep stage":mean(out),"Held-out studies with improvement":sum(float(x)>0 for x in out)}


if __name__ == "__main__":
    run(compute)

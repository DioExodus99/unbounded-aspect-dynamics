"""Can the same person give opposite reports in the same stage?."""
import numpy as np
import pandas as pd
from perspective_sleep import registry, primary
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=primary(root)
    c=d.groupby(["person","stage"]).any_report.agg(["min","max","size"])
    c=c[c["size"]>=2].copy()
    c["both"]=c["min"]!=c["max"]
    return {"People with repeated observations within stage":c.index.get_level_values(0).nunique(),"Eligible person-stage cells":len(c),
            "Fraction of repeated stages showing both reports, averaged by person":mean(c.both.groupby(level=0).mean())}


if __name__ == "__main__":
    run(compute)

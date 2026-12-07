"""Which sleep records can count as distinct observations?."""
import numpy as np
import pandas as pd
from perspective_sleep import registry, primary
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d,raw,listed=registry(root)
    return {"Rows across amendments":raw,"Latest active datasets listed":listed,"Latest active datasets with case rows":d.study.nunique(),
            "Distinct retained records":len(d),"Rows removed by version matching":raw-len(d),"Distinct study-specific subject IDs":d.person.nunique(),"Retained records missing stage":int(d.stage.isna().sum())}


if __name__ == "__main__":
    run(compute)

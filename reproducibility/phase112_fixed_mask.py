"""What happens at the independently fixed shortest mask delay?."""
import numpy as np
from perspective_mask import trials, fits
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=trials(root).query("task=='f'")
    assert d.soa.nunique()==1
    return {"Archived interval (integer ms)":int(d.soa.iloc[0]),"Fixed-delay trials":len(d),"Mean balanced two-interval accuracy":mean(d.groupby(["person","target"]).correct.mean().groupby(level=0).mean()),"Chance":.5}


if __name__ == "__main__":
    run(compute)

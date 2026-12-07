"""Does forgetting the content change the apparent signal contrast?."""
import numpy as np
import pandas as pd
from perspective_neural import signals, loss_change
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=signals(root).query("study=='oudiette'").dropna(subset=["report"]).copy()
    d["affirm"]=d.report.gt(0).astype(int)
    p=d.groupby(["person","stage","report"]).O1_late_slow.mean().unstack()
    g=d.groupby("report").size()
    return {"Code 0, no experience":int(g[0]),"Code 1, without recall":int(g[1]),"Code 2, with content":int(g[2]),
            "O1 slow fraction for any affirmation minus no experience":contrast(d,"affirm","O1_late_slow",1,0,["stage"]),
            "O1 slow fraction for recalled contents minus all other valid reports":contrast(d,"detail","O1_late_slow",1,0,["stage"]),
            "Person-stage cells containing all three codes":int(p.dropna().shape[0])}


if __name__ == "__main__":
    run(compute)

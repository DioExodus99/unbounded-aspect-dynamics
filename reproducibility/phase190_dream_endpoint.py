"""Does the interaction depend on remembering detail versus endorsing any experience?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    d=dreams(root).query("study=='oudiette'").copy()
    out={}
    for name,y in [("recalled details",d.report.eq(2)),("any affirmed experience",d.report.gt(0))]:
        d["y"]=y.astype(int)
        out[name+" interaction gain"]=mean(within(d,BASE+BANDS,products=PRODUCT).gain)
    return out


if __name__ == "__main__":
    run(compute)

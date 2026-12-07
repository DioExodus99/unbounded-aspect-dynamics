"""Does visibility improve prediction for a held-out observer?."""
import numpy as np
from perspective_mask import trials, fits
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=trials(root).dropna(subset=["pas"])
    loss=[]
    for who,te in d.groupby("person"):
        tr=d[d.person!=who]
        columns=["task","contrast","soa"]
        baseline=tr.correct.mean()
        def predict(keys):
            group=tr.groupby(keys).correct.agg(["sum","count"])
            group["p"]=(group["sum"]+4*baseline)/(group["count"]+4)
            return te.merge(group.p,on=keys,how="left").p
        p0=predict(columns).fillna(baseline)
        p1=predict(columns+["pas"]).fillna(p0)
        y=te.correct.to_numpy()
        loss.append(float(((p0-y)**2-(p1-y)**2).mean()))
    return {"Reduction in held-out Brier loss from adding visibility":mean(loss)}


if __name__ == "__main__":
    run(compute)

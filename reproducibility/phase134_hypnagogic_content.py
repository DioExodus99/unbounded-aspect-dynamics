"""Does waking-like thought differ from hypnagogic imagery in the same study?."""
import numpy as np
import pandas as pd
from perspective_neural import signals, loss_change
from perspective_stats import mean, contrast
from zipfile import ZipFile
from perspective_stats import run


def compute(root):
    d=signals(root).query("study=='oudiette' and report==2").copy()
    with ZipFile(root/"oudiette.zip") as z:
        labels=pd.read_csv(z.open("Data/Labels.csv"),dtype={"Case ID":str})
    d=d.merge(labels,on=None,left_on="case",right_on="Case ID",validate="one_to_one")
    d["imagery"]=d.Hypnagogia.map({"yes":1,"no":0})
    return {"Eligible coded content reports":int(d.imagery.notna().sum()),"Hypnagogic reports":int(d.imagery.eq(1).sum()),
            "O1 alpha fraction, hypnagogic minus other content":contrast(d.dropna(subset=["imagery"]),"imagery","O1_late_alpha",1,0,["stage"])}


if __name__ == "__main__":
    run(compute)

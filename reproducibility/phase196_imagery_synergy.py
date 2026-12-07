"""Does a signal interaction distinguish kinds of experience among affirmative reports?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    from zipfile import ZipFile
    import pandas as pd
    d=dreams(root).query("study=='oudiette' and report==2").copy()
    with ZipFile(root/"oudiette.zip") as z: labels=pd.read_csv(z.open("Data/Labels.csv"),dtype={"Case ID":str})
    d=d.merge(labels,left_on="case",right_on="Case ID",validate="one_to_one")
    d["y"]=d.Hypnagogia.map({"yes":1,"no":0});d=d.dropna(subset=["y"])
    return {"Coded positive-content reports":len(d),"Hypnagogic":int(d.y.sum()),"Interaction gain for hypnagogia vs other content":mean(within(d,BASE+BANDS,products=PRODUCT).gain)}


if __name__ == "__main__":
    run(compute)

"""DREAM v10 latest active rows. Keep study-specific IDs and unresolved reports explicit."""
import numpy as np
import pandas as pd
from perspective_stats import checked


def registry(root):
    a=pd.read_csv(checked(root,"Datasets.csv","27af95e3f146dc68b493a10d6884de000830bc4811e7791c3ab7f2091d7413dd"))
    b=pd.read_csv(checked(root,"Data records.csv","100a516116a787fea4818d647220b158d820c5607869f23841484abdfd906999"))
    latest=a[a["Latest amendment"] & ~a.Revoked]
    assert latest["Set ID"].is_unique
    d=b.merge(latest[["Set ID","Amendment","Common name"]],on=["Set ID","Amendment"],validate="many_to_one")
    assert not d.duplicated(["Set ID","Subject ID","Case ID"]).any()
    d=d.rename(columns={"Set ID":"study","Last sleep stage":"stage","Experience":"label"})
    d["person"]=d.study.astype(str)+":"+d["Subject ID"].astype(str)
    d["any_report"]=d.label.map({"Experience":1,"Without recall":1,"No experience":0})
    return d,len(b),len(latest)


def primary(root):
    d=registry(root)[0]
    return d[d.study.ne(2)].dropna(subset=["any_report","stage"]).copy()

"""Paired observations in the 353 people with an assigned instruction and session order."""
from zipfile import ZipFile

import pandas as pd
from perspective_stats import checked


def hands(root):
    path=checked(root,"DATA _Phenomenological_control.zip","ba36eb56a6521d6f471fd32ee88a7d86cf01cd351ec8c783493383de82767e55")
    with ZipFile(path) as z, z.open("Rubber hand illusion_all_groups.csv") as f:
        d=pd.read_csv(f,skipinitialspace=True)
    d=d[d.Instruction_Condition.isin([1,2,3]) & d.Firstcondition.isin(["A","S"])].copy()
    assert len(d)==d.Participant.nunique()==353
    for j in range(1,5):
        other="Asychronous" if j==3 else "Asynchronous"
        d[f"change{j}"]=d[f"S{j}.Synchronous"]-d[f"S{j}.{other}"]
    d["drift"]=d.PD_synchrony-d.PD_asynchrony
    d["expected"]=d.Expectancy_Sync-d.Expectancy_Async
    return d

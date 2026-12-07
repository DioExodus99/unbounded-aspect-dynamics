"""Compare N2 cue and silent opportunities within participants in Türker et al. (2023)."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

FILES = {
    "Trial_information_healthy_participants.csv": "13299dbf9f763c9dbe90a47b6b7148713488ed47ce29491e8c15cb9fa22be219",
    "Trial_information_participants_narcolepsy.csv": "c93c32bb2ff725ebd6b5e5c2c8cfe9da2db68f22252d85fa57a99968b38f739d",
    "Data_behavior_healthy.csv": "be5425ce24009b59a7d3baf1380ce2f41bbcb10ce404e4b67398383880edcb08",
    "Data_behavior_narcolepsy.csv": "9e1299eaf1ab2b21c084f034d6eafcd004dc3a73d93f85e56612e4af12827d38",
    "Marker_values.csv": "12b0b9057437bc2f8d6f94b8a9d8dbbd96a7615ecd5fd03ee2a03dceef47ca45",
    "AO_decode.zip": "b78a6ed18de8f559c6a20246113896f78d2864c75a7b7a6e01ef42afd80aa711",
    "cross_decod.zip": "968f833a5e3d0582b928c9cefe4d8440c13bf915ae2efd4021014e4bd0f08dab",
    "Decoding.zip": "25a5f13a46f5b623a606fb737929cc06fc5214c537e4d130e4937eed245838e6",
    "univariate_barplot.zip": "380242217bd5520b4553c583be4dd15520d83b0bfa8c7420ec5d6ea4ffae5642"
}


def verified(root, name):
    path = root / name
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream,"sha256").hexdigest()
    if digest != FILES[name]:
        raise ValueError(f"Source checksum mismatch for {name}")
    return path


def command(compute):
    parser = argparse.ArgumentParser(description=compute.__doc__)
    parser.add_argument("data",type=Path,help="Directory containing the named OSF files")
    print(json.dumps(compute(parser.parse_args().data),indent=2,allow_nan=False))


def summarize(values):
    v = np.asarray(values, dtype=float)
    draws = np.random.default_rng(73082).choice(v,(10000,len(v)),replace=True).mean(axis=1)
    return {"people":len(v),"mean":float(v.mean()),"bootstrap95":np.quantile(draws,[.025,.975]).tolist()}


def behavior(root, group, detailed=False):
    a = pd.read_csv(verified(root,f"Data_behavior_{group}.csv"))
    if detailed:
        suffix = {"healthy":"healthy_participants","narcolepsy":"participants_narcolepsy"}[group]
        b = pd.read_csv(verified(root,f"Trial_information_{suffix}.csv"))
        for left,right in [("Sujet","Subject"),("RT","RT"),("Presentation","Presentation"),("Micro_Arousal","Micro_Arousal")]:
            if not a[left].fillna(-999).equals(b[right].astype(a[left].dtype).fillna(-999)):
                raise ValueError(f"Detailed file failed row-alignment check: {left}")
        for column in ["OldNew_Resp","Stim_type","Stim","Nap_ID"]:
            a[column] = b[column]
    return a.loc[a.Sleep_stage.eq(2) & a.Micro_Arousal.eq(0)].copy()


def compute(root):
    result = {}
    for group in ["healthy","narcolepsy"]:
        d = behavior(root,group)
        rates = d.pivot_table(index="Sujet",columns="Presentation",values="IsResponse",aggfunc="mean").dropna()
        result[group] = {"counts":{str(int(c)):{"opportunities":len(g),"responses":int(g.IsResponse.sum())}
                                   for c,g in d.groupby("Presentation")},
                         "on":float(rates[1].mean()),"off":float(rates[0].mean()),
                         "paired_gain":summarize(rates[1]-rates[0])}
    return result


if __name__ == "__main__":
    command(compute)

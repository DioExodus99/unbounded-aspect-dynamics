"""Public visual-field trials and individual flash-illusion response tables."""
from pathlib import Path
from functools import lru_cache
import hashlib
import json
import re
import urllib.request
import numpy as np
import pandas as pd
from perspective_stats import mean
from timing_transients import heldout


def sources(root, study):
    manifest=Path(__file__).parent/"timing_sources"/(study+".json")
    for rec in json.loads(manifest.read_text()):
        path=root/rec["name"]
        if not path.exists():
            with urllib.request.urlopen(rec["url"],timeout=90) as response:
                raw=response.read()
            if hashlib.sha256(raw).hexdigest()!=rec["sha256"]:
                raise ValueError(f"Download mismatch for {path.name}")
            path.write_bytes(raw)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=rec["sha256"]:
            raise ValueError(f"Checksum mismatch for {path.name}")
        yield path


@lru_cache(maxsize=3)
def field(root,exp):
    paths=list(sources(root,"2x73g"))
    d=pd.read_csv(next(p for p in paths if p.stem==f"data_Ex{exp}")).rename(columns={"id":"person","resp":"answer"})
    assert d.answer.isin([0,1]).all() and not d.duplicated(["person","trial"]).any()
    # Protocol has six 80-trial blocks; never attribute a response to the preceding block.
    d=d.sort_values(["person","trial"]).reset_index(drop=True)
    d["block"]=(d.trial-1)//80
    prev=d.groupby(["person","block"])
    d["prev_lag"]=prev.soa.shift();d["prev_answer"]=prev.answer.shift()
    ok=d.prev_lag.notna()
    assert (d.loc[ok,"prev_lag"]==d.loc[ok,"psoa"]).all()
    return d


def per(d, mask):
    return d.loc[mask].groupby("person").answer.mean()


def matched(d, positive, column="answer", strata=("soa","vf")):
    v=d.copy()
    v["positive"]=positive
    p=v.groupby(["person",*strata,"positive"])[column].mean().unstack().dropna()
    return (p[True]-p[False]).groupby(level="person").mean()


@lru_cache(maxsize=1)
def flashes(root):
    data=[]
    for p in sources(root,"ew7jm"):
        who,setting=re.fullmatch(r"Subj(\d+)_(lab|online)",p.stem,re.I).groups()
        d=pd.read_excel(p)
        d=d.iloc[:,:3].copy()
        d.columns=["condition","offset","rate"]
        d=d.dropna()
        d["person"]=int(who);d["setting"]=setting.lower()
        data.append(d)
    v=pd.concat(data,ignore_index=True)
    assert v.rate.between(0,1).all() and not v.duplicated(["person","setting","condition","offset"]).any()
    return v


def flash_rate(d,kind,select):
    v=d[(d.condition==kind)&select]
    return v.groupby("person").rate.mean()

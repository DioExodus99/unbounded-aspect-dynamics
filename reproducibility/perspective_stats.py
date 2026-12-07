"""Common participant-level summaries for Phases 98–147. Intervals are descriptive."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd


def checked(root, name, digest):
    path = root / name
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != digest:
            raise ValueError(f"Source version mismatch: {name}")
    return path


def mean(values):
    v = np.asarray(values, dtype=float)
    v = v[np.isfinite(v)]
    if len(v)==0:
        raise ValueError("No eligible observations")
    draws = np.random.default_rng(98147).choice(v,(3000,len(v))).mean(axis=1)
    return {"n":len(v),"estimate":float(v.mean()),"interval":np.quantile(draws,[.025,.975]).tolist()}


def contrast(d, factor, value, high, low, strata=()):
    cells = d.groupby(["person",*strata,factor],observed=True)[value].mean().unstack()
    pairs = cells[[high,low]].dropna()
    diff = pairs[high] - pairs[low]
    return mean(diff.groupby(level=0).mean())


def run(compute):
    p = argparse.ArgumentParser(description=compute.__doc__)
    p.add_argument("data",type=Path,help="Directory of original research data files")
    print(json.dumps(compute(p.parse_args().data),indent=2,allow_nan=False))

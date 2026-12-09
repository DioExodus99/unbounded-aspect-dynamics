"""Common numeric and file conventions for the frozen pump series."""
import csv
from pathlib import Path
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"reproducibility"/"ion_forecast"))
from forecast import decode_sphere, release_track, workbook  # previous phase's audited input layout


def fit(x, y, test):
    y = np.asarray(y)
    if len(np.unique(y)) < 2:
        return np.full(len(test), (y.sum()+0.5)/(len(y)+1))
    standard = StandardScaler().fit(x)
    model = LogisticRegression(C=1, solver="lbfgs", tol=1.e-10, max_iter=3000)
    model.fit(standard.transform(x), y)
    return model.predict_proba(standard.transform(test))[:, 1]


def width(u, v, w):
    return sum(np.linalg.norm(i-j, axis=-1) for i, j in ((u,v),(v,w),(w,u)))/2


def brier(y, p):
    return float(np.mean((np.asarray(y)-np.asarray(p))**2))


def tsv(path, rows):
    if not rows:
        raise ValueError(f"No rows for {path}")
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: (f"{v:.10g}" if isinstance(v, (float, np.floating)) else v) for k,v in row.items()})

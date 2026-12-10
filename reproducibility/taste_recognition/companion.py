"""Check water recognition threshold against adjacent-dose ordering in a separate cohort."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

SHA = "1e86a4674524f4b67ad18dc223a9d2391b60202806546279dcc7e72d6a3130d5"


def analyze(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected Zhang workbook")
    threshold, ratings = (
        pd.read_excel(path, sheet_name=name, header=None).set_index(0)
        for name in ("3.2 Recognition Threshold", "3.1 Salty sensitive group")
    )
    ids = [f"A{i}" for i in range(1, 69)]
    assert threshold.iloc[2, 12] == "RT(g/L)"
    x = threshold.loc[ids, 13].to_numpy(float)
    blocks = [
        ratings.loc[ids, start : start + 7]
        .apply(pd.to_numeric, errors="coerce")
        .to_numpy()
        for start in (1, 11, 21, 31)
    ]
    delta = np.diff(np.stack(blocks, axis=1), axis=2)
    valid = np.isfinite(delta)
    correct = (delta > 1e-10).sum(axis=(1, 2))
    ties = (np.abs(delta) <= 1e-10).sum(axis=(1, 2))
    n = valid.sum(axis=(1, 2))
    y = (correct + 0.5 * ties) / n
    assert np.all(n > 0) and np.all(np.isfinite(x) & (x > 0))
    rng = np.random.default_rng(55205)
    picks = rng.integers(len(x), size=(5000, len(x)))
    rx, ry = (rankdata(v[picks], axis=1) for v in (x, y))
    rx -= rx.mean(axis=1, keepdims=True)
    ry -= ry.mean(axis=1, keepdims=True)
    den = np.sqrt((rx**2).sum(axis=1) * (ry**2).sum(axis=1))
    reps = np.divide(
        (rx * ry).sum(axis=1), den, out=np.full(len(den), np.nan), where=den > 0
    )
    good = np.isfinite(reps)
    return dict(
        people=len(x),
        recognized_threshold_levels=len(np.unique(x)),
        pairs=int(n.sum()),
        correct=int(correct.sum()),
        ties=int(ties.sum()),
        reversed=int((n - correct - ties).sum()),
        mean_order_score=y.mean(),
        rho=spearmanr(x, y).statistic,
        ci95=np.quantile(reps[good], [0.025, 0.975]).tolist(),
        defined_draws=int(good.sum()),
        sha256=SHA,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    (args.output / "companion.json").write_text(
        json.dumps(analyze(args.workbook), indent=2, allow_nan=False) + "\n"
    )

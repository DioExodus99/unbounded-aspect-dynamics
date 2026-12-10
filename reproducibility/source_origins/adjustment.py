"""Check the influence of case mix using two independent least-squares calculations."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import lstsq
from human import DATA, prepare, read_archive


def run(archive):
    d = prepare(read_archive(archive))
    exposure = (d["arm"] == 0).astype(float)
    outcome = (d["delta"] >= 10).astype(float)
    factors = [d["pid"], d["claim"], d["session"], np.minimum(d["start"] // 10, 9)]
    groups = [np.unique(f, return_inverse=True)[1] for f in factors]
    design = np.column_stack([np.ones(len(exposure)), exposure,
                              *(idx == level for idx in groups for level in range(1, max(idx) + 1))])
    beta, _, rank, _ = lstsq(design, outcome)
    residual = np.column_stack([exposure, outcome])
    for iteration in range(1, 1001):
        for idx in groups:
            totals = np.bincount(idx)
            for column in residual.T:
                column -= (np.bincount(idx, weights=column) / totals)[idx]
        max_mean = max(abs(np.bincount(idx, weights=col) / np.bincount(idx)).max()
                       for idx in groups for col in residual.T)
        if max_mean < 1e-12:
            break
    else:
        raise ArithmeticError("Residualization did not converge")
    x, y = residual.T
    ss = x @ x
    slope = (x @ y) / ss
    assert ss > 0 and abs(slope - beta[1]) < 1e-9
    report = dict(rows=len(x), columns=design.shape[1], rank=int(rank),
                  independent_minus_shared=float(beta[1]), residualized_slope=float(slope),
                  residualized_indicator_ss=float(ss), sweeps=iteration,
                  largest_residual_group_mean=float(max_mean))
    (DATA / "adjustment.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", required=True, type=Path)
    run(parser.parse_args().archive)

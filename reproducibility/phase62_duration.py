"""Measure the longest sustained scalp response in the Phase 61 pulse windows."""
import argparse
import json
from itertools import groupby

import numpy as np

from phase61_response_order import ROOT, load_run_epochs, table


def durations(epochs, minimum):
    signs = ((epochs > 0).sum(axis=0) >= minimum).astype(int)
    signs -= ((epochs < 0).sum(axis=0) >= minimum).astype(int)
    widths = []
    for site in signs.T:
        runs = [len(list(bins)) for polarity, bins in groupby(site) if polarity != 0]
        longest = max(runs, default=0)
        widths.append(20 * longest if longest >= 2 else 0)
    return widths


def load_data(bids, cache):
    previous = json.loads((ROOT / "results/phase61_response_order.json").read_text())["runs"]
    data = []
    for row in previous:
        epochs, checksum = load_run_epochs(bids, row, cache)
        if checksum != row["pulse_window_sha256"]:
            raise ValueError(f"Phase 61 pulse digest mismatch for {row['participant']} run {row['run']}")
        data.append((row, epochs))
    return data


def args():
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument("bids", type=Path)
    parser.add_argument("--cache", type=Path)
    return parser.parse_args()


if __name__ == "__main__":
    options = args()
    results = []
    for row, epochs in load_data(options.bids, options.cache):
        widths = durations(epochs, 23)
        if [w > 0 for w in widths] != [t is not None for t in row["first_onset_ms"]]:
            raise ValueError("Duration and onset disagree on response detection")
        results.append({"participant": row["participant"], "run": row["run"],
                        "experience": int(row["experience"]), "site_duration_ms": widths,
                        "max_duration_ms": max(widths)})
    print(json.dumps(results, indent=2))

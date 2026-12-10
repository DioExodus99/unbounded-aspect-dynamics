"""Independently check the primary endpoint and the published ledger."""
import argparse
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd

from data import CUES, IDS, MODELS, NODES, RECIPES, TARGETS, load


def independent_primary(folder):
    original = pd.read_csv(folder / "BehavioralData_Exp2.csv")
    crosswalk = pd.read_csv(folder / "Neural_behavior_Exp2.csv")[["Sub", "trigger", "Cond"]]
    physical = original.rename(columns={"sub": "Sub"}).drop(columns="Cond").merge(
        crosswalk, on=["Sub", "trigger"], validate="one_to_one")
    for field in ["HbO", "HbR"]:
        other = pd.read_csv(folder / f"allbeta{field}.csv").rename(columns={"conditions": "Cond"})
        values = other.iloc[:, 2:]
        other[field] = values.median(axis=1).where(values.count(axis=1) >= 17)
        physical = physical.merge(other[["Sub", "Cond", field]], validate="one_to_one", on=["Sub", "Cond"])
    physical = physical.sort_values(["Sub", "order"])
    for col, grouping in [("prior", ["Sub"]), ("prior_soup", ["Sub", "Soup"])]:
        prev = physical.groupby(grouping).Salty.shift()
        physical[col] = (prev == "Regular").astype(int)
        physical[col+"_seen"] = prev.notna().astype(int)
    losses = []
    for soup, salty in RECIPES:
        d = physical[(physical.Soup == soup) & (physical.Salty == salty)]
        with_cues = d.assign(regular=(d["Visual cue"] == CUES[1]).astype(int),
                             reduced=(d["Visual cue"] == CUES[2]).astype(int))
        frame = with_cues.set_index(["Sub", "Visual cue"])
        columns = ["regular", "reduced", "order", "prior", "prior_seen",
                   "prior_soup", "prior_soup_seen", "HbO", "HbR", "Saltiness"]
        for fold in range(4):
            train_ids = IDS[(IDS-1) % 4 != fold]
            train_trials = with_cues[with_cues.Sub.isin(train_ids)]
            scale = train_trials[["HbO", "HbR"]].std(ddof=0).to_numpy()
            rows = []
            for person in IDS:
                profiles = frame.loc[person].loc[CUES, columns].to_numpy(float)
                for left, right in [(1, 0), (2, 0), (1, 2)]:
                    diff = profiles[left] - profiles[right]
                    diff[7:9] /= scale
                    rows.append([person, *diff])
            arr = np.array(rows)
            train = np.isin(arr[:, 0], train_ids)
            y = arr[:, -1]
            errors = []
            for width in (7, 9):
                x = arr[:, 1:1+width]
                rms = np.sqrt(np.average(x[train]**2, axis=0))
                x = x/np.where(rms > 0, rms, 1)
                # Equivalent ridge fit via a different numerical solver.
                extra = np.eye(width)*np.sqrt(train.sum()*0.10)
                aug = np.vstack([x[train], extra])
                beta = np.linalg.lstsq(aug, np.r_[y[train], np.zeros(width)], rcond=None)[0]
                errors.append((y[~train]-x[~train]@beta)**2)
            losses.extend(np.stack(errors, axis=1))
    return np.sqrt(np.mean(losses, axis=0))


def verify(source, results):
    recipes, names, _ = load(source)
    summary = json.loads((results/"summary.json").read_text())
    ledger = pd.read_csv(results/"phases.tsv.gz", sep="\t")
    assert list(ledger.phase) == list(range(36173, 46173))
    expected = [(s, f, name, out, model, node) for (s, f), name, out, model, node in
                itertools.product(RECIPES, names, TARGETS, MODELS, NODES)]
    assert expected == list(ledger.iloc[:, 1:7].itertuples(index=False, name=None))
    n = ledger.filter(regex=r"^people_fold_").to_numpy()
    for ref, column in [("reference", "reference_mse"), ("signal", "signal_mse")]:
        losses = ledger.filter(regex=f"^{ref}_mse_fold_").to_numpy()
        np.testing.assert_allclose((losses*n).sum(axis=1)/n.sum(axis=1), ledger[column], atol=1.1e-8)
    gain = ledger.filter(regex=r"^gain_fold_").to_numpy()
    assert np.all(np.abs(gain) > 1.0e-8)
    assert list("".join("+" if g>0 else "-" for g in row) for row in gain) == ledger.fold_signs.tolist()
    np.testing.assert_allclose(ledger.reference_mse-ledger.signal_mse, ledger.gain, atol=2e-8)
    pages = pd.concat([pd.read_csv(f, sep="\t") for f in sorted((results/"browse").glob("*.tsv"))])
    pd.testing.assert_frame_equal(ledger[pages.columns], pages.reset_index(drop=True))
    values = independent_primary(source)
    primary = summary["primary"]
    np.testing.assert_allclose(values, [primary["context_rmse"], primary["signal_rmse"]], atol=1e-12, rtol=0)
    print(f"10,000 distinct grid rows, 40,000 checks, 20 public pages; independent RMSE {values}.")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("source", type=Path)
    args.add_argument("results", type=Path)
    v = args.parse_args()
    verify(v.source, v.results)

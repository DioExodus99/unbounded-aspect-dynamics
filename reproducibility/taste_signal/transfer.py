"""Transport the fixed signal slopes to the same-recipe odor trials."""
import argparse
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

from analyze import FOLDS, STABILIZER, basis, contrasts, fit
from data import HERE, IDS, digest, fetch, load


def load_odors(folder):
    sources = json.loads((HERE / "transfer_sources.json").read_text())
    for name, info in sources.items():
        if digest(folder / name) != info["sha256"]:
            raise ValueError(name)
    neural = pd.read_csv(folder / "Neural_behavior_Exp1.csv")
    behavior = pd.read_csv(folder / "BehavioralData.csv").rename(
        columns={"Saltness": "Saltiness", " Flavor": "Flavor"})
    trial_key = ["Sub", "trigger"]
    cols = ["Soup", "Taste", "Flavor", "Saltiness", "Palatability", "Order"]
    compared = [d.set_index(trial_key, verify_integrity=True).sort_index() for d in (neural, behavior)]
    pd.testing.assert_frame_equal(compared[0][cols], compared[1][cols])
    key = ["Sub", "Cond"]
    sites = [s for s in neural if re.fullmatch(r"S\d+D\d+", s)]
    assert len(sites) == 20
    neural = neural.set_index(key, verify_integrity=True).sort_index()
    for color in ("HbO", "HbR"):
        coefficients = pd.read_csv(folder / f"allbeta{color}.csv").set_index(key, verify_integrity=True).sort_index()
        assert neural.index.equals(coefficients.index) and sites == list(coefficients)
        if color == "HbO":
            np.testing.assert_allclose(neural[sites], coefficients, rtol=6e-7, atol=1e-18, equal_nan=True)
        neural[color] = coefficients.median(axis=1).where(coefficients.count(axis=1) >= 10)
    trials = neural.reset_index().sort_values(["Sub", "Order"])
    previous = trials.groupby(["Sub", "Soup"]).Condition.shift()
    controls = ["Order"]
    for condition in ["LowSalt", "MPG_IMP", "Bacon", "SoySauce"]:
        trials["prior_" + condition] = (previous == condition).astype(int)
        controls.append("prior_" + condition)
    subsets = {}
    for soup in ("Egg", "Corn"):
        odors = trials[(trials.Soup == soup) & trials.Condition.isin(["Bacon", "SoySauce"])]
        assert (odors.Taste == "Reduced-salt").all() and odors.WithinSoupPosition.between(2, 4).all()
        pair = [odors[odors.Condition == c].set_index("Sub").loc[IDS] for c in ["Bacon", "SoySauce"]]
        raw = np.stack([d[["HbO", "HbR"]].to_numpy() for d in pair], axis=1)
        context = pair[0][controls].to_numpy() - pair[1][controls].to_numpy()
        outcome = (pair[0].Saltiness - pair[1].Saltiness).to_numpy()
        subsets[soup] = (raw, context, outcome)
    return subsets


def context_forecast(x, y, train):
    # An unrestricted intercept is equivalent to centering the scaled training data.
    rms = np.sqrt((x[train]**2).mean(axis=0))
    x = x / np.where(rms > 0, rms, 1)
    centered = x - x[train].mean(axis=0)
    centered_y = y[train] - y[train].mean()
    gram = centered[train].T @ centered[train] + train.sum()*STABILIZER*np.eye(x.shape[1])
    beta = np.linalg.solve(gram, centered[train].T @ centered_y)
    return y[train].mean() + centered @ beta


def evaluate(packaging, odors):
    result = []
    for soup, recipe in [("Egg", packaging[0]), ("Corn", packaging[2])]:
        pkg_signal = basis(recipe.signals[:, :, 0], np.ones(len(IDS), dtype=bool), "linear_pair")
        design = np.concatenate((contrasts(recipe.context), contrasts(pkg_signal)), axis=-1)
        slopes = fit(design, contrasts(recipe.reports))[-2:, 0]
        raw, ctx, target = odors[soup]
        assert np.isfinite(raw).all()
        errors = np.zeros((len(IDS), 2))
        for fold in range(4):
            train = FOLDS != fold
            test = ~train
            std = raw[train].std(axis=(0, 1))
            assert (std > 0).all()
            # Centering each chromophore cancels in the bacon-minus-soy contrast.
            offset = ((raw[:, 0]-raw[:, 1])/std) @ slopes
            baseline = context_forecast(ctx, target, train)
            augmented = offset + context_forecast(ctx, target-offset, train)
            errors[test] = (target[test, None]-np.stack([baseline[test], augmented[test]], axis=1))**2
        delta = errors[:, 0]-errors[:, 1]
        result.append({"soup": soup, "people": len(target), "odor_trials": 2*len(target),
                       "frozen_slopes": slopes.tolist(), "context_rmse": np.sqrt(errors[:, 0].mean()),
                       "transfer_rmse": np.sqrt(errors[:, 1].mean()), "mse_gain": delta.mean(),
                       "fold_mse_gain": [delta[FOLDS == f].mean() for f in range(4)]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packaging_folder", type=Path)
    parser.add_argument("odor_folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    fetch(args.odor_folder, "transfer_sources.json")
    results = evaluate(load(args.packaging_folder)[0], load_odors(args.odor_folder))
    args.output.write_text(json.dumps(results, indent=2)+"\n")
    print(args.output.read_text())

"""Ten-question study. Recompute the empirical and formal checks."""
import argparse
import itertools
import json
import sys
import urllib.request
from fractions import Fraction
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reproducibility/taste_signal"))
from analyze import FOLDS, basis, contrasts, fit
from data import IDS, digest, fetch, load

INPUTS = {
    "localization.xlsx": (
        "https://osf.io/download/6ae525e5abed0e6ba2d48888/",
        "716cda7c0d387f88742fbbbc1affd7d88ad550258075844cc788740cf160e849"),
    "kronemer.xlsx": (
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC9707162.1/41467_2022_35117_MOESM3_ESM.xlsx",
        "19887cd2fe5d93b1951c673f3abbf9c02bd1396dd345c469ef249f816abfacda"),
}


def crisps():
    # Rama et al., Tables 1 and 2. Order: small, medium, large. Panel means only.
    metrics = {"peak_sodium_mg_per_kg": [4847, 3481, 2713], "sodium_area_mg_s_per_kg": [150000, 100000, 90000],
               "peak_rating": [9.48, 8.10, 6.01], "rating_area": [476, 358, 257]}
    a = np.array([20, 40, 50])
    b = np.array([17, 22, 20])
    return {"group_means": metrics, "small_minus_large": {k: v[0]-v[-1] for k, v in metrics.items()},
            "sodium_peak_s": a.tolist(), "perception_peak_s": b.tolist(),
            "sodium_minus_perception_s": (a-b).tolist(),
            "matching_rank_order": bool(np.array_equal(np.argsort(a), np.argsort(b)))}


def error_summary(loss, folds):
    gains = loss[:, 0]-loss[:, 1]
    return {"people": len(loss), "reference_rmse": float(np.sqrt(loss[:, 0].mean())),
            "augmented_rmse": float(np.sqrt(loss[:, 1].mean())), "mean_mse_gain": float(gains.mean()),
            "fold_mse_gains": [float(gains[folds == f].mean()) for f in range(4)]}


def shared_rating_shift():
    path = ROOT / "results/experience_bridge/taste.tsv.gz"
    assert digest(path) == "e898ad32e2418d8ee344599ec852749967819da0158dd347964afc38f9d8d846"
    data = pd.read_csv(path, sep="\t")
    water = data[data.block.isin([0, 2, 4, 6])]
    wide = water.pivot(index="person", columns=["block", "level"], values="log_rating").sort_index(axis=1)
    assert wide.shape == (68, 32) and list(wide.index) == list(range(1, 69))
    folds = (wide.index.to_numpy()-1) % 4
    values = wide.to_numpy().reshape(68, 4, 8)
    pairs = np.stack([values[:, j]-values[:, i] for i, j in itertools.combinations(range(4), 2)], axis=1)
    errors = np.full((68, 6, 8, 2), np.nan)
    for fold in range(4):
        test = folds == fold
        reference = np.nanmean(pairs[~test], axis=0)
        residual = pairs[test]-reference
        for dose in range(8):
            others = np.delete(residual, dose, axis=2)
            shift = np.nanmedian(others, axis=2)
            shift[np.isfinite(others).sum(axis=2) < 6] = np.nan
            errors[test, :, dose, 0] = residual[:, :, dose]**2
            errors[test, :, dose, 1] = (residual[:, :, dose]-shift)**2
    assert np.array_equal(np.isfinite(errors[..., 0]), np.isfinite(errors[..., 1]))
    result = error_summary(np.nanmean(errors, axis=(1, 2)), folds)
    result["evaluable_differences"] = int(np.isfinite(errors[..., 0]).sum())
    result["observed_ratings"] = int(np.isfinite(values).sum())
    return result


def latencies(book):
    sheet = pd.read_excel(book, sheet_name="Figure 2", skiprows=19)
    result = {}
    for label, col in [("VAN", 3), ("N2", 4), ("TAP", 8), ("P3", 5)]:
        v = pd.to_numeric(sheet.iloc[:, col], errors="coerce").dropna()
        available = sheet.iloc[:, 7 if label == "TAP" else 1].notna().sum()
        result[label] = dict(valid_channels=len(v), listed_channels=int(available),
                             median_ms=float(v.median()), span_ms=[float(v.min()), float(v.max())])
    return result


def regional_profiles(packaging, book):
    recipes, names, _ = load(packaging)
    sites = pd.read_excel(book, sheet_name="S2 Localization E2", header=1)
    coord = sites[["Source–detector", "MNI x (mm)"]].drop_duplicates()
    assert len(coord) == 34 and coord.iloc[:, 0].is_unique
    groups = [coord.loc[coord.iloc[:, 1]*sign > 0].iloc[:, 0].map(names.index).tolist() for sign in (-1, 1)]
    assert list(map(len, groups)) == [17, 17] and sorted(sum(groups, [])) == list(range(1, 35))
    regions = []
    for recipe in recipes:
        sides = []
        for group in groups:
            values = recipe.signals[:, :, group, 0]
            med = np.nanmedian(values, axis=2)
            med[np.isfinite(values).sum(axis=2) < 9] = np.nan
            sides.append(med)
        regions.append(np.stack(sides, axis=-1))
    assert np.isfinite(regions).all()
    return recipes, regions


def bilateral_loss(recipes, regions, omitted=None):
    keep = np.ones(len(IDS), dtype=bool)
    if omitted is not None:
        keep[omitted] = False
    losses = np.full((4, len(IDS), 2), np.nan)
    ratios = []
    for index, (recipe, region) in enumerate(zip(recipes, regions)):
        target = contrasts(recipe.reports[:, :, :1])
        ctx = contrasts(recipe.context)
        for fold in range(4):
            train = keep & (FOLDS != fold)
            test = keep & (FOLDS == fold)
            z = basis(region, train, "linear_pair")
            main = np.concatenate((ctx, contrasts(z), contrasts(z*z)), axis=-1)
            joined = np.concatenate((main, contrasts(np.prod(z, axis=2, keepdims=True))), axis=-1)
            for i, x in enumerate((main, joined)):
                beta = fit(x[train], target[train])
                losses[index, test, i] = ((target[test]-x[test]@beta)**2).mean(axis=(1, 2))
            if omitted is None:
                chart = basis(region, train, "DNE")
                d = np.linalg.norm(contrasts(z[test]), axis=-1)
                chord = np.linalg.norm(contrasts(chart[test]), axis=-1)
                den = 1+(z[test]**2).sum(axis=2)
                factor = 2/np.sqrt(den[:, [1, 2, 1]]*den[:, [0, 0, 2]])
                np.testing.assert_allclose(chord, d*factor, atol=1e-14)
                ratios.extend((chord[d > 0]/d[d > 0]).tolist())
    return np.mean(losses[:, keep], axis=0), ratios


def bilateral(packaging, book):
    recipes, regions = regional_profiles(packaging, book)
    loss, ratios = bilateral_loss(recipes, regions)
    result = error_summary(loss, FOLDS)
    dropped = []
    for i in range(30):
        omit, _ = bilateral_loss(recipes, regions, i)
        dropped.append(np.mean(omit[:, 0]-omit[:, 1]))
    se = np.sqrt(29/30*np.sum((dropped-np.mean(dropped))**2))
    radius = t.ppf(.975, 29)*se
    result["jackknife_ci95"] = [result["mean_mse_gain"]-radius, result["mean_mse_gain"]+radius]
    result["median_DNE_chord_over_raw_distance"] = float(np.median(ratios))
    return result


def two_causes():
    # Fair physical bit X. Error flips a bit with probability 1/4.
    # Model 1: latent state follows noisy X; report reads that state.
    # Model 2: latent state is independent of X; the report separately follows noisy X.
    records = {}
    for model in [1, 2]:
        cells = {(x, r): Fraction(0) for x, r in itertools.product(range(2), repeat=2)}
        agreement = Fraction(0)
        for x, noise, other in itertools.product(range(2), repeat=3):
            weight = Fraction(1, 4)*[Fraction(3, 4), Fraction(1, 4)][noise]
            sensory = x^noise if model == 1 else other
            report = sensory if model == 1 else x^noise
            cells[x, report] += weight
            agreement += weight * (sensory == report)
        records[str(model)] = {"joint_X_report": [str(v) for v in cells.values()],
                               "P_X_one": str(cells[1, 0]+cells[1, 1]),
                               "P_report_one": str(cells[0, 1]+cells[1, 1]),
                               "P_perfect_sensory_proxy_agrees_with_report": str(agreement)}
    return records


def main(folder, output):
    folder.mkdir(parents=True, exist_ok=True)
    for name, (url, hashed) in INPUTS.items():
        path = folder/name
        if not path.exists():
            with urllib.request.urlopen(url, timeout=90) as response:
                path.write_bytes(response.read())
        if digest(path) != hashed:
            raise ValueError(f"Input fingerprint mismatch: {name}")
    fetch(folder/"packaging")
    results = {"crystals": crisps(), "water": shared_rating_shift(), "latencies": latencies(folder/"kronemer.xlsx"),
               "bilateral": bilateral(folder/"packaging", folder/"localization.xlsx"), "two_causes": two_causes()}
    output.write_text(json.dumps(results, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    main(args.cache, args.output)

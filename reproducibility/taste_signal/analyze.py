"""Score the locked, participant-held-out fixed-recipe analysis."""
import argparse
import csv
import gzip
import json
from pathlib import Path

import numpy as np
from scipy.stats import t

from data import IDS, MODELS, NODES, RECIPES, TARGETS, load

FOLDS = (IDS - 1) % 4
FIRST_PHASE = 36173
STABILIZER = 0.10


def contrasts(trials):
    return trials[:, [1, 2, 1]] - trials[:, [0, 0, 2]]


def basis(raw, train, model):
    center = raw[train].mean(axis=(0, 1))
    scale = raw[train].std(axis=(0, 1))
    a, b = np.moveaxis((raw - center) / np.where(scale > 0, scale, 1), -1, 0)
    if model == "HbO":
        features = [a]
    elif model == "HbR":
        features = [b]
    elif model == "linear_pair":
        features = [a, b]
    elif model == "DNE":
        radius = a*a + b*b
        features = [2*a / (1+radius), 2*b / (1+radius), (radius-1) / (1+radius)]
    elif model == "quadratic_pair":
        features = [a, b, a*a, a*b, b*b]
    else:
        raise ValueError(model)
    return np.stack(features, axis=-1)


def fit(x, y):
    """Flatten training pairs and fit both targets as separate right-hand sides."""
    design = x.reshape(-1, x.shape[-1])
    rms = np.sqrt(np.mean(design**2, axis=0))
    rms = np.where(rms > 0, rms, 1)
    design = design / rms
    gram = design.T @ design + len(design) * STABILIZER * np.eye(design.shape[1])
    return np.linalg.solve(gram, design.T @ y.reshape(-1, y.shape[-1])) / rms[:, None]


def predictions(recipe, site, model, omitted=None):
    ctx = contrasts(recipe.context)
    observed = contrasts(recipe.reports)
    raw = recipe.signals[:, :, site]
    eligible = np.isfinite(raw).all(axis=(1, 2))
    if omitted is not None:
        eligible[omitted] = False
    # Axes: participant, pair, outcome, comparator/context, fitted, rotated.
    errors = np.full((len(IDS), 3, 2, 3), np.nan)
    for fold in range(4):
        train = eligible & (FOLDS != fold)
        test = eligible & (FOLDS == fold)
        if train.sum() < 12 or test.sum() < 4:
            continue
        signal = basis(raw, train, model)
        design = np.concatenate((ctx, contrasts(signal)), axis=-1)
        beta_context = fit(ctx[train], observed[train])
        beta_full = fit(design[train], observed[train])
        residual = lambda pred: (observed[test] - pred)**2
        errors[test, :, :, 0] = residual(ctx[test] @ beta_context)
        errors[test, :, :, 1] = residual(design[test] @ beta_full)
        rotated = []
        for shift in (1, 2):
            other = contrasts(np.roll(signal[test], shift, axis=1))
            rotated.append(residual(np.concatenate((ctx[test], other), axis=-1) @ beta_full))
        errors[test, :, :, 2] = np.mean(rotated, axis=0)
    return errors


def pooled(recipes, model, omitted=None):
    # Each person has the same weight irrespective of the number of predictions.
    errors = np.stack([predictions(recipe, 0, model, omitted)[:, :, 0, :2].mean(axis=1)
                       for recipe in recipes])
    values = errors.mean(axis=0)
    valid = np.isfinite(values).all(axis=1)
    return values[valid], FOLDS[valid]


def model_summary(recipes, model, jackknife=True):
    losses, folds = pooled(recipes, model)
    delta = losses[:, 0] - losses[:, 1]
    row = {"model": model, "people": len(losses), "context_rmse": np.sqrt(losses[:, 0].mean()),
           "signal_rmse": np.sqrt(losses[:, 1].mean()), "mse_gain": delta.mean(),
           "fold_mse_gain": [delta[folds == i].mean() for i in range(4)]}
    if jackknife:
        leaveout = []
        for omitted in range(len(IDS)):
            errors, _ = pooled(recipes, model, omitted)
            leaveout.append(np.mean(errors[:, 0] - errors[:, 1]))
        se = np.sqrt((len(IDS)-1)/len(IDS) * sum((leaveout - np.mean(leaveout))**2))
        radius = t.ppf(.975, len(IDS)-1) * se
        row.update(jackknife_se=se, ci95=[float(delta.mean()-radius), float(delta.mean()+radius)])
    return row


def checks(errors, target, node):
    # Returns equal-person fold means and pooled means for the declared node.
    pairs = [0, 1, 2] if node in (0, 4) else [node-1]
    ref = 2 if node == 4 else 0
    losses = errors[:, pairs, target, :].mean(axis=1)[:, [ref, 1]]
    good = np.isfinite(losses).all(axis=1)
    counts, first, second = [], [], []
    for fold in range(4):
        test = good & (FOLDS == fold)
        counts.append(int(test.sum()))
        values = losses[test].mean(axis=0) if test.any() else (np.nan, np.nan)
        first.append(values[0])
        second.append(values[1])
    pooled_loss = losses[good].mean(axis=0) if good.any() else (np.nan, np.nan)
    return counts, np.array(first), np.array(second), pooled_loss


def rounded(x):
    return "" if not np.isfinite(x) else f"{x:.8f}"


def phase_record(phase, recipe, site, target, model, node, value):
    counts, ref, full, aggregate = value
    delta = ref - full
    signs = "".join("?" if not np.isfinite(d) else "+" if d > 1e-12 else "-" if d < -1e-12 else "0" for d in delta)
    return [phase, *recipe, site, target, model, node, *counts, *map(rounded, ref),
            *map(rounded, full), *map(rounded, delta), signs,
            *map(rounded, aggregate), rounded(aggregate[0]-aggregate[1])]


def run(folder, out):
    recipes, names, audit = load(folder)
    out.mkdir(exist_ok=True, parents=True)
    phase = FIRST_PHASE
    header = ["phase", "soup", "formulation", "signal", "report", "encoding", "node"]
    for column in ["people", "reference_mse", "signal_mse", "gain"]:
        header.extend([f"{column}_fold_{n}" for n in range(1, 5)])
    header.extend(["fold_signs", "reference_mse", "signal_mse", "gain"])
    rows, behavioral = [], []
    for spec, recipe in zip(RECIPES, recipes):
        target = recipe.reports[:, :, 0]
        spread = np.ptp(target, axis=1)
        changes = np.abs(contrasts(target))
        behavioral.append({"soup": spec[0], "formulation": spec[1], "people": len(spread),
                           "people_with_different_ratings": int((spread > 0).sum()),
                           "mean_within_person_range": float(spread.mean()),
                           "different_pairs": int((changes > 0).sum()), "pairs": int(changes.size)})
        for site, site_name in enumerate(names):
            per_model = {model: predictions(recipe, site, model) for model in MODELS}
            for outcome, label in enumerate(TARGETS):
                for model, errors in per_model.items():
                    for n, node in enumerate(NODES):
                        rows.append(phase_record(phase, spec, site_name, label, model, node,
                                                 checks(errors, outcome, n)))
                        phase += 1
    assert len(rows) == 10000 and phase == 46173
    assert all(min(row[7:11]) >= 4 for row in rows)
    # Plain-text pages are browsable directly in GitHub. The compressed ledger stores every fold loss.
    text_rows = ["\t".join(header), *["\t".join(map(str, row)) for row in rows]]
    (out / "phases.tsv.gz").write_bytes(gzip.compress(("\n".join(text_rows)+"\n").encode(), mtime=0))
    browse = out / "browse"
    browse.mkdir(exist_ok=True)
    short = [0, 1, 2, 3, 4, 5, 6, -4, -3, -2, -1]
    for start in range(0, len(rows), 500):
        page = rows[start:start+500]
        with (browse / f"{page[0][0]}-{page[-1][0]}.tsv").open("w") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerows([[row[i] for i in short] for row in [header, *page]])
    fixed = [model_summary(recipes, model) for model in MODELS]
    dose = {}
    for pos, soup in [(0, "Egg"), (2, "Corn")]:
        changes = recipes[pos+1].reports[:, :, 0].mean(axis=1) - recipes[pos].reports[:, :, 0].mean(axis=1)
        dose[soup] = {"mean_regular_minus_reduced": float(changes.mean()),
                      "people_higher": int((changes > 1e-12).sum()),
                      "people_tied": int((np.abs(changes) <= 1e-12).sum())}
    summary = {"audit": audit, "primary": fixed[2], "median_signal_models": fixed,
               "within_recipe": behavioral, "dose_check": dose, "numbered_phases": len(rows),
               "heldout_checks": len(rows)*4}
    (out / "summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k not in ("audit", "median_signal_models")}, indent=2))


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("source_folder", type=Path)
    args.add_argument("output_folder", type=Path)
    inputs = args.parse_args()
    run(inputs.source_folder, inputs.output_folder)

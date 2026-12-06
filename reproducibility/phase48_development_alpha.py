"""Exploratory no-cue development analysis. Requires NumPy, SciPy, and MNE."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import log_ndtr

from phase48_waveform_qc import audit


MODEL_COLUMNS = {"power": 8, "report_phase": 10, "sensitivity_phase": 12}


def designs(training, testing):
    # Standardize contrast among targets only. Catch trials have zero contrast term.
    target_contrast = training[training[:, 1] == 1, 2]
    mean = np.array([target_contrast.mean(), training[:, 3].mean(), training[:, 4].mean()])
    scale = np.array([target_contrast.std(), training[:, 3].std(), training[:, 4].std()])
    scale[scale == 0] = 1

    def transform(rows):
        _, present, contrast, time, power, phase_sin, phase_cos = rows.T
        contrast, time, power = ((np.column_stack((contrast, time, power)) - mean) / scale).T
        return np.column_stack((
            np.ones(len(rows)), present, present * contrast, time, present * time,
            power, present * power, present * contrast * power,
            phase_sin, phase_cos, present * phase_sin, present * phase_cos,
        ))

    return transform(training), transform(testing)


def fit(design, response):
    sign = 2 * response - 1

    def objective(beta):
        z = sign * (design @ beta)
        log_prob = log_ndtr(z)
        ratio = np.exp(-0.5 * z**2 - 0.5 * np.log(2 * np.pi) - log_prob)
        penalty = beta.copy()
        penalty[0] = 0
        return -log_prob.sum() + 0.5 * (penalty @ penalty), -(design.T @ (sign * ratio)) + penalty

    fit_result = minimize(objective, np.zeros(design.shape[1]), jac=True, method="L-BFGS-B")
    if not fit_result.success:
        raise RuntimeError(f"Probit fit failed: {fit_result.message}")
    return fit_result.x


def scores(training, testing):
    x_train, x_test = designs(training, testing)
    output = {}
    for name, width in MODEL_COLUMNS.items():
        beta = fit(x_train[:, :width], training[:, 0])
        z = (2 * testing[:, 0] - 1) * (x_test[:, :width] @ beta)
        output[name] = float(-log_ndtr(z).mean())
    return output


def summarize(records):
    records = {subject: item for subject, item in records.items()
               if {row[1] for row in item["features"]} == {0, 1}}
    if len(records) < 3:
        raise ValueError("Need at least three development subjects with present and catch trials")
    subjects = sorted(records)
    trials = {subject: np.array(records[subject]["features"]) for subject in subjects}
    folds = {subject: scores(np.vstack([trials[s] for s in subjects if s != subject]),
                             trials[subject]) for subject in subjects}
    matrix = np.array([[folds[subject][model] for model in MODEL_COLUMNS] for subject in subjects])
    rng = np.random.default_rng(48)
    indices = rng.integers(0, len(subjects), (10000, len(subjects)))
    comparisons = {}
    for label, baseline, extended in [("report_phase_gain", 0, 1),
                                      ("sensitivity_phase_gain", 1, 2),
                                      ("total_phase_gain", 0, 2)]:
        delta = matrix[:, baseline] - matrix[:, extended]
        comparisons[label] = {
            "mean_gain_nats_per_trial": float(delta.mean()),
            "descriptive_95_percent_interval": np.quantile(delta[indices].mean(axis=1),
                                                           [0.025, 0.975]).tolist(),
            "participants_improved": int(np.sum(delta > 0)),
        }
    pooled = np.vstack(list(trials.values()))
    design, _ = designs(pooled, pooled)
    beta = fit(design, pooled[:, 0])
    return {
        "subjects": subjects,
        "present_trials": int(pooled[:, 1].sum()),
        "catch_trials": int((pooled[:, 1] == 0).sum()),
        "hits": int(np.sum((pooled[:, 1] == 1) & (pooled[:, 0] == 1))),
        "false_alarms": int(np.sum((pooled[:, 1] == 0) & (pooled[:, 0] == 1))),
        "mean_participant_log_loss": dict(zip(MODEL_COLUMNS, matrix.mean(axis=0).tolist())),
        "comparisons": comparisons,
        "pooled_phase_terms_sin_cos": {
            "catch_latent_response_tendency": beta[8:10].tolist(),
            "present_minus_catch_sensitivity": beta[10:12].tolist(),
        },
        "participant_log_loss": folds,
        "recording_qc": {subject: records[subject]["qc"] for subject in subjects},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    extract = commands.add_parser("extract")
    extract.add_argument("bdf", type=Path)
    extract.add_argument("events", type=Path)
    extract.add_argument("output", type=Path)
    analyze = commands.add_parser("analyze")
    analyze.add_argument("feature_dir", type=Path)
    args = parser.parse_args()
    if args.command == "extract":
        qc, features = audit(args.bdf, args.events, collect_features=True)
        args.output.write_text(json.dumps({"qc": qc, "features": features}) + "\n")
    else:
        files = sorted(args.feature_dir.glob("*.json"))
        if any(path.stem not in {f"{sid:02}" for sid in range(1, 25)} for path in files):
            parser.error("Only development subject IDs 01–24 are permitted")
        records = {path.stem: json.loads(path.read_text()) for path in files}
        print(json.dumps(summarize(records), indent=2))

"""Early-to-late prediction using shared and participant-specific phase coefficients."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import log_ndtr, ndtr

from phase48_development_alpha import designs, fit


def adjustment(x, y, offset):
    sign = 2 * y - 1

    def objective(beta):
        z = sign * (offset + x @ beta)
        log_p = log_ndtr(z)
        ratio = np.exp(-0.5 * z**2 - 0.5 * np.log(2 * np.pi) - log_p)
        return -log_p.sum() + 8 * (beta @ beta), -x.T @ (sign * ratio) + 16 * beta

    result = minimize(objective, np.zeros(x.shape[1]), jac=True, method="L-BFGS-B")
    if not result.success:
        raise RuntimeError(result.message)
    return result.x


def loss(y, latent):
    return float(-log_ndtr((2 * y - 1) * latent).mean())


def analyze(records):
    subjects = sorted(records)
    early, late = {}, {}
    for sid in subjects:
        data = records[sid]
        ordered = data[np.argsort(data[:, 3], kind="stable")]
        cut = len(ordered) // 2
        if cut < 1 or ordered[cut, 3] - ordered[cut - 1, 3] < 0.7:
            raise ValueError(f"Insufficient data or overlapping windows at split for {sid}")
        early[sid], late[sid] = ordered[:cut], ordered[cut:]

    pool = np.vstack(list(early.values()))
    train_x, _ = designs(pool, pool)
    shared = fit(train_x, pool[:, 0])
    full_adjustments, test_inputs, scores = {}, {}, {}
    for sid in subjects:
        y, test_y = early[sid][:, 0], late[sid][:, 0]
        _, x = designs(pool, early[sid])
        _, test_x = designs(pool, late[sid])
        intercept_target = adjustment(x[:, :2], y, x @ shared)
        base, test_base = x @ shared + x[:, :2] @ intercept_target, test_x @ shared + test_x[:, :2] @ intercept_target
        main = adjustment(x[:, 8:10], y, base)
        full = adjustment(x[:, 8:12], y, base)
        full_adjustments[sid] = full
        test_inputs[sid] = (test_y, test_base, test_x[:, 8:12])
        scores[sid] = {
            "calibration_trials": len(y), "evaluation_trials": len(test_y),
            "evaluation_catch_trials": int(np.sum(late[sid][:, 1] == 0)),
            "evaluation_false_alarms": int(np.sum((test_y == 1) & (late[sid][:, 1] == 0))),
            "baseline": loss(test_y, test_base),
            "personal_shared_phase": loss(test_y, test_base + test_x[:, 8:10] @ main),
            "personal_full_phase": loss(test_y, test_base + test_x[:, 8:12] @ full),
        }

    for sid in subjects:
        y, base, x = test_inputs[sid]
        scores[sid]["other_person_phase"] = float(np.mean([
            loss(y, base + x @ full_adjustments[other]) for other in subjects if other != sid
        ]))

    rng = np.random.default_rng(50)
    draws = rng.integers(0, len(subjects), size=(10000, len(subjects)))
    pairs = {
        "personal_phase_gain": ("baseline", "personal_full_phase"),
        "personal_sensitivity_interaction_gain": ("personal_shared_phase", "personal_full_phase"),
        "own_over_other_person_gain": ("other_person_phase", "personal_full_phase"),
    }
    comparisons = {}
    for name, (baseline, extension) in pairs.items():
        delta = np.array([scores[s][baseline] - scores[s][extension] for s in subjects])
        comparisons[name] = {
            "mean_gain_nats_per_trial": float(delta.mean()),
            "descriptive_95pct_interval": np.quantile(delta[draws].mean(axis=1), [.025, .975]).tolist(),
            "people_improved": int((delta > 0).sum()),
        }
    return {
        "participants": len(subjects),
        **{key: sum(scores[s][key] for s in subjects) for key in (
            "calibration_trials", "evaluation_trials", "evaluation_catch_trials", "evaluation_false_alarms")},
        "mean_participant_log_loss": {key: float(np.mean([scores[s][key] for s in subjects]))
                                     for key in ("baseline", "personal_shared_phase", "personal_full_phase",
                                                 "other_person_phase")},
        "comparisons": comparisons, "participant_scores": scores,
    }


def positive_control():
    rng = np.random.default_rng(500)
    records = {}
    for sid in range(24):
        n = 400
        preferred = 2 * np.pi * sid / 24
        phase = rng.uniform(-np.pi, np.pi, n)
        present = rng.binomial(1, .8, n)
        contrast = rng.normal(size=n) * present
        power = rng.normal(size=n)
        z = -1 + present + .2 * contrast + .1 * power + 1.2 * np.cos(phase - preferred)
        y = rng.binomial(1, ndtr(z))
        records[sid] = np.column_stack((y, present, contrast, 2 * np.arange(n), power,
                                        np.sin(phase), np.cos(phase)))
    result = analyze(records)["comparisons"]
    if any(result[k]["mean_gain_nats_per_trial"] <= 0 for k in ("personal_phase_gain", "own_over_other_person_gain")):
        raise AssertionError("Participant-specific signal was not recovered")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("feature_dir", type=Path, help="Phase 49 revised development feature directory")
    args = parser.parse_args()
    published = json.loads((Path(__file__).resolve().parents[1] / "results/phase49_timing_sensitivity.json").read_text())
    records = {}
    for sid, checks in sorted(published["by_participant"].items()):
        if sid not in {f"{i:02}" for i in range(1, 25)}:
            raise ValueError("Unexpected subject in manifest")
        entry = json.loads((args.feature_dir / f"{sid}.json").read_text())
        if any(entry["qc"][key] != checks[key] for key in ("bdf_sha256", "events_sha256")):
            raise ValueError(f"Input provenance mismatch for {sid}")
        records[sid] = np.asarray(entry["features"], dtype=float)
    if len(records) != 24 or sum(map(len, records.values())) != 6552:
        raise ValueError("Phase 49 development trial count mismatch")
    print(json.dumps({"development_eeg": analyze(records), "synthetic_positive_control": positive_control()}, indent=2))

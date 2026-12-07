"""Score the cross-experiment transfers and render all 100 phase records."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from models import NAMES, controls, fit, lift, predict, separation
from observations import TASKS, ROOT, read_archive, split_audit
from reports import write_reports


def rmse(errors):
    return 100 * np.sqrt(np.mean(errors ** 2))


def transfer(source_task, target_task, source, target, scale, seed):
    _, source_start, source_end = source
    ids, start, end = target
    model = fit(source_start, source_end, scale)
    forecasts = predict(start, model)
    clipped = {k: np.clip(v, 0, 1) for k, v in forecasts.items()}
    scores, individual = [], []
    for name in NAMES:
        errors = clipped[name] - end
        scores.append(dict(source=source_task, target=target_task, scale=scale, model=name,
                           rmse_pp=rmse(errors), first_rmse_pp=rmse(errors[:, 0]),
                           second_rmse_pp=rmse(errors[:, 1]),
                           clipped_coordinates=int(np.count_nonzero(clipped[name] != forecasts[name]))))
        for i, sid in enumerate(ids):
            individual.append(dict(source=source_task, target=target_task, scale=scale, observer=int(sid),
                model=name, base_a=start[i, 0], base_b=start[i, 1], target_a=end[i, 0], target_b=end[i, 1],
                pred_a=clipped[name][i, 0], pred_b=clipped[name][i, 1], rmse_pp=rmse(errors[i])))
    errors = {k: np.mean((clipped[k] - end) ** 2, axis=1) for k in ("sphere", "plane")}
    rng = np.random.default_rng(seed)
    ix = rng.integers(len(ids), size=(10000, len(ids)))
    diff = 100 * (np.sqrt(errors["sphere"][ix].mean(axis=1)) - np.sqrt(errors["plane"][ix].mean(axis=1)))
    lo, hi = np.quantile(diff, [0.025, 0.975])
    paired = dict(target=target_task, scale=scale, difference_pp=rmse(clipped["sphere"] - end) -
                  rmse(clipped["plane"] - end), low_pp=lo, high_pp=hi,
                  people_sphere_lower=int(np.sum(errors["sphere"] < errors["plane"])))
    parameters = {k: v.tolist() if isinstance(v, np.ndarray) else v for k, v in model.items()}
    parameters.update(source=source_task, target=target_task)
    return scores, individual, paired, parameters


def score(folder, output):
    dest = output / "results/sphere_relations"
    dest.mkdir(parents=True, exist_ok=True)
    archive = {k: read_archive(k) for k in TASKS}
    controls_result = controls()
    scores, individuals, paired, models, audits, samples, records = [], [], [], [], [], [], []
    phase = 1354
    for j, target_task in enumerate(TASKS):
        source_task = TASKS[j ^ 1]
        target = archive[target_task]
        ids, baseline, outcome = target
        for scale in (1.0, 0.5, 2.0):
            sc, ind, pair, model = transfer(source_task, target_task, archive[source_task], target,
                                             scale, 135400 + j)
            scores.extend(sc)
            individuals.extend(ind)
            paired.append(pair)
            models.append(model)
            if scale == 1:
                primary = pd.DataFrame(ind)
        change = abs(separation(baseline) - separation(outcome))
        i0, i1 = np.triu_indices(len(ids), 1)
        audit, split_results = split_audit(target_task, folder, ids, baseline, outcome, 145300 + j)
        audits.append(audit)
        samples.extend(split_results)
        start_points, end_points = lift(baseline, 1), lift(outcome, 1)
        # Post hoc diagnostic: distance to the baseline constant-reading circle.
        k = baseline[:, 1]
        normalized = (end_points[:, 1] + k * end_points[:, 2]) / np.hypot(1, k)
        reading_gap = np.degrees(abs(np.arcsin(np.clip(normalized, -1, 1)) - np.arctan(k)))
        y_gap = np.degrees(abs(np.arcsin(end_points[:, 1]) - np.arcsin(start_points[:, 1])))
        audit["median_constant_b_deg"] = np.median(reading_gap)
        audit["median_constant_y_deg"] = np.median(y_gap)
        for i, observer in enumerate(ids):
            a, b = start_points[i], end_points[i]
            angle = np.degrees(np.arctan2(np.linalg.norm(np.cross(a, b)), a @ b))
            row = dict(phase=phase, target=target_task, source=source_task, observer=int(observer),
                       angle_deg=angle, constant_b_gap_deg=reading_gap[i], fixed_y_gap_deg=y_gap[i], mean_pairwise_change_deg=float(change[(i0 == i) | (i1 == i)].mean()),
                       base_a=baseline[i, 0], base_b=baseline[i, 1], target_a=outcome[i, 0], target_b=outcome[i, 1])
            for name in NAMES:
                p = primary[(primary.observer == observer) & (primary.model == name)].iloc[0]
                for measure in ("pred_a", "pred_b", "rmse_pp"):
                    row[name + "_" + measure] = p[measure]
            records.append(row)
            phase += 1
    assert (len(records), phase) == (98, 1452)
    for name, data in (("scores", scores), ("forecasts", individuals), ("paired", paired),
                       ("geometry", audits), ("splits", samples), ("observers", records)):
        pd.DataFrame(data).to_csv(dest / (name + ".tsv"), sep="\t", index=False, float_format="%.12g")
    for name, data in (("parameters", models), ("controls", controls_result)):
        (dest / (name + ".json")).write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    write_reports(output, records, controls_result, audits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_folder", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT)
    args = parser.parse_args()
    score(args.raw_folder, args.output)

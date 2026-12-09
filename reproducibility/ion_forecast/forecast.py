"""Phase 10058. Compare sodium-contact forecasts on two held-out molecular-dynamics runs."""
import argparse
import csv
import hashlib
from io import BytesIO
from itertools import groupby
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import openpyxl
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


SOURCE = ("https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-026-11442-y/"
          "MediaObjects/42003_2026_11442_MOESM3_ESM.xlsx")
SHA256 = "3d0b7e5e2765d768a89f3ba50303c6327ecb26b973c19b6c0c62a47835001de1"
ROOT = Path(__file__).resolve().parents[2]
EXPLORATORY = ("water_fraction", "protein_count", "elapsed_time")
MODELS = ("persistence", "prevalence", "sphere", "sphere_width", "add_rotation",
          "two_dne_pairs", "same_readings_plain", "ordinary_counts")


def workbook(path):
    if path is None:
        with urlopen(SOURCE, timeout=60) as response:
            data = response.read()
    else:
        data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("Workbook digest differs from the frozen version.")
    return openpyxl.load_workbook(BytesIO(data), read_only=True, data_only=True)


def release_track(sheet, contact_col, energy_col):
    """Return time, rotation, water and protein counts, and two total energies."""
    records = []
    for row in sheet.iter_rows(min_row=4, values_only=True):
        if row[1] is None:
            continue
        if row[1] != row[contact_col] or row[1] != row[energy_col]:
            raise ValueError("The source timestamps do not align.")
        es_water, es_protein, _, lj_water, lj_protein, _ = row[energy_col+1:energy_col+7]
        records.append((row[1], row[2], row[contact_col+1], row[contact_col+2],
                        es_protein + lj_protein, es_water + lj_water))
    values = np.asarray(records, dtype=float)
    if not np.array_equal(values[:, 0], np.arange(len(values))) or not np.isfinite(values).all():
        raise ValueError("Missing frame or non-finite value in the source.")
    return values


def decode_sphere(pair):
    radius_sq = (pair**2).sum(axis=1)
    sphere = np.column_stack((2*pair, radius_sq-1)) / (1+radius_sq)[:, None]
    recovered = sphere[:, :2] / (1-sphere[:, 2:3])
    if not np.allclose(recovered, pair, rtol=0, atol=1.e-10):
        raise ArithmeticError("DNE decoding lost precision.")
    return recovered


def samples(track):
    time, angle, water, protein, e_protein, e_water = track.T
    t = np.arange(4, len(time)-10)
    t = t[protein[t] > 0]
    ends = np.arange(1, 9)
    future = t[:, None] + ends
    event = np.any((protein[future] == 0) & (protein[future+1] == 0) & (protein[future+2] == 0), axis=1)
    space = np.column_stack((protein, water))
    def edge(i, j):
        return np.linalg.norm(space[t+i] - space[t+j], axis=1)
    width = (edge(-4, -2) + edge(-2, 0) + edge(0, -4))/2
    closeness = np.arctan2(np.sqrt(water[t]+0.5), np.sqrt(protein[t]+0.5))
    motion = angle[t]/36
    energy = (e_protein[t]-e_water[t])/100
    first, second = np.column_stack((closeness, width)), np.column_stack((motion, energy))
    four = np.column_stack((first, second))
    numeric = np.column_stack((protein[t], water[t], protein[t]-protein[t-4],
                               water[t]-water[t-4], motion, energy))
    features = {"sphere": first[:, :1], "sphere_width": first, "add_rotation": four[:, :3],
                "two_dne_pairs": np.column_stack((decode_sphere(first), decode_sphere(second))),
                "same_readings_plain": four, "ordinary_counts": numeric,
                "water_fraction": ((water[t]+0.5)/(water[t]+protein[t]+1))[:, None],
                "protein_count": protein[t, None], "elapsed_time": t[:, None]}
    return t, event.astype(int), features


def predict(train, test):
    _, y_train, training = train
    t_test, _, testing = test
    prevalence = float(y_train.mean())
    fallback = (y_train.sum() + 0.5)/(len(y_train)+1)
    outputs = {"persistence": np.zeros(len(t_test)), "prevalence": np.full(len(t_test), prevalence)}
    for key, x in training.items():
        if len(np.unique(y_train)) == 1:
            outputs[key] = np.full(len(t_test), fallback)
            continue
        scaling = StandardScaler().fit(x)
        model = LogisticRegression(C=1, solver="lbfgs", tol=1.e-10, max_iter=3000)
        model.fit(scaling.transform(x), y_train)
        outputs[key] = model.predict_proba(scaling.transform(testing[key]))[:, 1]
    if np.max(abs(outputs["two_dne_pairs"]-outputs["same_readings_plain"])) >= 1.e-8:
        raise ArithmeticError("Decoded and direct readings produced different forecasts.")
    return outputs


def tsv(path, header, rows):
    with path.open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            writer.writerow([f"{v:.9f}" if isinstance(v, (float, np.floating)) else v for v in row])


def run(source, out):
    wb = workbook(source)
    tracks = {5: release_track(wb["Fig.3"], 4, 8), 35: release_track(wb["Fig.4"], 8, 20)}
    if [len(v) for v in tracks.values()] != [401, 801]:
        raise ValueError("Unexpected run lengths.")
    data = {run_id: samples(track) for run_id, track in tracks.items()}
    rows, scores, inventories = [], [], []
    methods = MODELS + EXPLORATORY
    for train, test in ((5, 35), (35, 5)):
        t, labels, _ = data[test]
        probs = predict(data[train], data[test])
        rows.extend((train, test, time, label, *(probs[m][i] for m in methods))
                    for i, (time, label) in enumerate(zip(t, labels)))
        protein = tracks[test][:, 3]
        segments = [(z, len(list(group))) for z, group in groupby(protein == 0)]
        spells = sum(z and length >= 3 for z, length in segments)
        starts = spells - int(segments[0][0] and segments[0][1] >= 3)
        inventories.append((test, len(protein), int(tracks[test][-1, 0]), len(t), int(labels.sum()), spells, starts))
        for grid, mask in (("all", np.ones(len(t), dtype=bool)), ("10ns", t % 10 == 0)):
            for model in methods:
                error = np.mean((probs[model][mask]-labels[mask])**2)
                scores.append((grid, test, model, mask.sum(), labels[mask].sum(), error))
    for grid in ("all", "10ns"):
        for model in methods:
            selected = [r for r in scores if r[0] == grid and r[2] == model and r[1] != "equal_run_mean"]
            scores.append((grid, "equal_run_mean", model, sum(r[3] for r in selected), sum(r[4] for r in selected),
                           np.mean([r[-1] for r in selected])))
    out.mkdir(parents=True, exist_ok=True)
    tsv(out/"forecasts.tsv", ["train_run", "test_run", "time_ns", "future_contact_loss", *methods], rows)
    tsv(out/"scores.tsv", ["grid", "test_run", "model", "forecasts", "positive_windows", "brier"], scores)
    tsv(out/"inventory.tsv", ["run", "frames", "end_ns", "eligible_windows", "positive_windows",
                                "zero_contact_spells_3_samples", "onsets_after_positive"], sorted(inventories))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, help="Original supplementary XLSX. Default downloads it.")
    parser.add_argument("--out", type=Path, default=ROOT/"results"/"ion_forecast")
    args = parser.parse_args()
    run(args.workbook, args.out)

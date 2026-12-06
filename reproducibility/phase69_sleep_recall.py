"""Test whether successive-second alpha activity helps predict reported dream content in N2."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

import mne
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler


def verify(path, expected):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "md5").hexdigest() != expected:
            raise ValueError(f"Unexpected source archive: {path}")


def features(signal, sample_rate):
    """Measure mean log alpha fraction and lag-one correlation over 30 one-second windows."""
    blocks = signal[-30 * sample_rate:].reshape(30, sample_rate)
    blocks = blocks - blocks.mean(axis=1, keepdims=True)
    power = np.abs(np.fft.rfft(blocks * np.hanning(sample_rate), axis=1)) ** 2
    numerator = power[:, 8:13].sum(axis=1)
    denominator = power[:, 4:26].sum(axis=1)
    if np.any(numerator <= 0) or np.any(denominator <= 0):
        return None
    log_fraction = np.log(numerator / denominator)
    if min(np.std(log_fraction[1:]), np.std(log_fraction[:-1])) < 1e-12:
        return None
    value = [float(log_fraction.mean()), float(np.corrcoef(log_fraction[:-1], log_fraction[1:])[0, 1])]
    return value if np.isfinite(value).all() else None


def extract(archive, records_text, home):
    rows = list(csv.DictReader(io.StringIO(records_text)))
    data = []
    excluded = Counter()
    for r in rows:
        if r["Last sleep stage"] != "2":
            excluded["other_stage"] += 1
            continue
        if r["Experience"] not in ("0","2"):
            excluded["intermediate_or_unknown_report"] += 1
            continue
        if float(r["Proportion artifacts"]) > 0.20:
            excluded["file_artifact_fraction_over_20_percent"] += 1
            continue
        if home and 1 in [int(n) for n in re.findall(r"\d+", r["Remarks"])]:
            excluded["Fp1_O1_marked_bad"] += 1
            continue
        prefix = "Data/PSG/" if home else "Dream_YoungAdults/Data/PSG/"
        try:
            edf = archive.read(prefix + r["Filename"])
        except zipfile.BadZipFile:
            excluded["unreadable_source_zip_entry"] += 1
            continue
        raw = mne.io.read_raw_edf(io.BytesIO(edf), preload=True, verbose="ERROR")
        if home:
            signal = raw.get_data(picks=["EEG Fp1-O1"])[0]
        else:
            frontal, occipital = raw.get_data(picks=["Fp1", "O1"])
            signal = frontal - occipital
        rate = int(raw.info["sfreq"])
        if rate != raw.info["sfreq"] or rate != int(r["EEG sample rate"]) or len(signal) < 30 * rate:
            raise ValueError(f"Bad time base: {r['Case ID']}")
        x = features(signal, rate)
        if x is None:
            excluded["undefined_spectrum_or_lag_correlation"] += 1
            continue
        data.append({"subject":r["Subject ID"], "case":r["Case ID"], "label":int(r["Experience"] == "2"),
                     "mean_log_alpha_fraction":x[0],"lag_one_correlation":x[1]})
    return data, dict(excluded)


def arrays(rows):
    return (np.array([[r["mean_log_alpha_fraction"], r["lag_one_correlation"]] for r in rows]),
            np.array([r["label"] for r in rows]), np.array([r["subject"] for r in rows]))


def weights(people):
    counts = Counter(people)
    return np.array([1 / counts[p] for p in people])


def forecast(train_x, train_y, train_people, test_x, columns):
    w = weights(train_people)
    if columns == 0:
        return np.full(len(test_x), np.average(train_y, weights=w))
    train = train_x[:, :columns]
    scaler = StandardScaler().fit(train, sample_weight=w)
    model = LogisticRegression(C=1, solver="lbfgs", tol=1e-10, max_iter=1000)
    model.fit(scaler.transform(train), train_y, sample_weight=w)
    return model.predict_proba(scaler.transform(test_x[:, :columns]))[:, 1]


MODELS = ("training_rate","mean_alpha","mean_alpha_and_timing")


def evaluate(y, people, predictions):
    w = weights(people)
    return {name:{"brier":float(np.average((y-prob)**2,weights=w)),
                  "auc":float(roc_auc_score(y,prob,sample_weight=w))}
            for name,prob in predictions.items()}


def home_scores(rows):
    x,y,people = arrays(rows)
    predictions = {name:np.empty(len(rows)) for name in MODELS}
    for person in sorted(set(people)):
        test = people == person
        for n,name in enumerate(MODELS):
            predictions[name][test] = forecast(x[~test],y[~test],people[~test],x[test],n)
    # Comparisons within one held-out person use a single model fit. Pooling ranks
    # across different folds can produce misleading AUCs for training-rate forecasts.
    mixed = [p for p in sorted(set(people)) if len(set(y[people == p])) == 2]
    result = {}
    for name, prob in predictions.items():
        aucs = [roc_auc_score(y[people == p], prob[people == p]) for p in mixed]
        result[name] = {"brier":float(np.average((y-prob)**2,weights=weights(people))),
                        "mean_within_person_auc":float(np.mean(aucs)) if aucs else None,
                        "people_with_both_labels":len(mixed)}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("records", type=Path)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    verify(args.archive, "36ddc1ffe4e2867acbeb51c6382601f2")
    verify(args.records, "1e534fb7627bf772a1f97e04179d0f0f")
    with zipfile.ZipFile(args.archive) as z:
        rows,excluded = extract(z,args.records.read_text(encoding="utf-8-sig"),home=True)
    print(json.dumps({"excluded":excluded,"subjects":len({r["subject"] for r in rows}),"label_counts":Counter(r["label"] for r in rows),
                      "scores":home_scores(rows),"features":rows},indent=2))

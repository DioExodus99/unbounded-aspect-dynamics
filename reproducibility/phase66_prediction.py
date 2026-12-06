"""Compare fixed, person-held-out predictions of later experience reports."""
import json
from collections import Counter
from itertools import combinations

import numpy as np
from sklearn.linear_model import LogisticRegression
from phase61_response_order import ROOT


def held_out(x, labels, people):
    predictions = np.empty(len(labels))
    for subject in sorted(set(people)):
        test = people == subject
        train = ~test
        counts = Counter(people[train])
        weights = np.array([1 / counts[p] for p in people[train]])
        if x.shape[1] == 0:
            predictions[test] = np.average(labels[train], weights=weights)
        else:
            model = LogisticRegression(C=1, solver="lbfgs", tol=1e-10, max_iter=1000)
            model.fit(x[train], labels[train], sample_weight=weights)
            predictions[test] = model.predict_proba(x[test])[:, 1]
    return predictions


def person_brier(labels, prob, people):
    errors = (labels - prob) ** 2
    return float(np.mean([errors[people == p].mean() for p in sorted(set(people))]))


def load_features():
    runs = json.loads((ROOT / "results/phase61_response_order.json").read_text())["runs"]
    widths = json.loads((ROOT / "results/phase62_duration.json").read_text())
    order_features = []
    for r, w in zip(runs, widths, strict=True):
        if (r["participant"],r["run"]) != (w["participant"],w["run"]):
            raise ValueError("Cohort order mismatch")
        onset = r["first_onset_ms"]
        sites = [int(t is not None) for t in onset]
        pairs = [int(np.sign(onset[j]-onset[i])) if sites[i] and sites[j] else 0
                 for i,j in combinations(range(len(sites)), 2)]
        order_features.append([sum(sites)/6, *sites, *pairs])
    network = np.array(order_features)
    duration = np.array([[r["max_duration_ms"]/200] for r in widths])
    y = np.array([int(r["experience"]) for r in runs])
    people = np.array([r["participant"] for r in runs])
    return runs, y, people, network, duration


if __name__ == "__main__":
    _, y, people, network, duration = load_features()
    models = {"report_rate": network[:, :0], "duration": duration, "spread": network[:, :1],
              "spread_duration": np.c_[network[:, :1],duration],
              "spread_sites_order": network, "spread_sites_order_duration": np.c_[network,duration]}
    errors = {name:person_brier(y, held_out(x,y,people), people) for name,x in models.items()}
    print(json.dumps(errors, indent=2))

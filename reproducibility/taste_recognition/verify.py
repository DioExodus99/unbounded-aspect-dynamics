"""Reconstruct raw task records and independently check the complete phase table."""

import argparse
import csv
import hashlib
import json
from collections import defaultdict, Counter
from itertools import product
from pathlib import Path
from statistics import mean

import numpy as np
import openpyxl
from scipy import stats

ATTR = ("Salty", "Sweet", "Acid", "Lemon", "Basil")
METHOD = (
    "recalled any",
    "recalled moderate or strong",
    "recalled strong",
    "live dominant",
    "live applicable",
)
RECIPES = [f"S{i:02d}" for i in range(1, 15)]
WINDOW = ("beginning", "middle", "finish", "anywhere")


def check_value(actual, expected):
    if expected is None or np.isnan(expected):
        assert actual in (None, "NA")
    else:
        assert abs(float(actual) - expected) < 2e-11, (actual, expected)


def records(path):
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3"
    )
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)

    def rows(name):
        it = iter(book[name].values)
        next(it)
        return it

    simple = defaultdict(list)
    for _, person, stimulus, _, _, result, *_ in rows("RecognitionTask"):
        if person:
            simple[person].append((stimulus, result))
    active = np.zeros((14, 5, 4), bool)
    for recipe, second, attribute, quantity in rows("Stimuli"):
        if recipe in RECIPES and attribute in ATTR and quantity > 0:
            active[
                RECIPES.index(recipe), ATTR.index(attribute), (int(second) - 1) // 10
            ] = True
    active[:, :, 3] = active[:, :, :3].any(axis=2)
    raw = []
    for name, prefix in [("AEF-RATA", "AEF_"), ("TDS", "TDS_"), ("TCATA", "TCATA_")]:
        ids = sorted(p for p in simple if p.startswith(prefix))
        source = list(rows(name))
        cube = np.zeros((len(ids), 14, 5, 3))
        if name == "AEF-RATA":
            for _, p, recipe, period, attr, score, *rest in source:
                if recipe in RECIPES and attr in ATTR:
                    cube[
                        ids.index(p),
                        RECIPES.index(recipe),
                        ATTR.index(attr),
                        ("A", "E", "F").index(period),
                    ] = (
                        score or 0
                    )
            alternatives = [(cube >= i).astype(float) for i in (1, 2, 3)]
        else:
            grouped = defaultdict(list)
            for panel, p, recipe, time, attr, score, *rest in source:
                if recipe in RECIPES:
                    grouped[p, recipe].append((time, attr, score))
            cube[:] = np.nan
            for (p, recipe), events in grouped.items():
                stop = events[-1][0]
                if (
                    stop <= 0
                    or events[0][0] != 0
                    or events[-1][1] != "STOP"
                    or any(
                        a[0] > b[0] or a[1] == "STOP"
                        for a, b in zip(events, events[1:])
                    )
                ):
                    continue
                area = np.zeros((5, 3))
                states = set()
                for (t, attr, score), (next_t, _, __) in zip(events, events[1:]):
                    if name == "TDS":
                        states.clear()
                    if score:
                        states.add(attr)
                    else:
                        states.discard(attr)
                    for third in range(3):
                        overlap = max(
                            0,
                            min(next_t, (third + 1) * stop / 3)
                            - max(t, third * stop / 3),
                        )
                        for label in states.intersection(ATTR):
                            area[ATTR.index(label), third] += overlap
                cube[ids.index(p), RECIPES.index(recipe)] = (
                    area / (stop / 3) >= 0.2 - 1e-12
                )
            alternatives = [cube]
        for a in alternatives:
            raw.append((ids, np.concatenate((a, a.max(axis=3, keepdims=True)), axis=3)))
    book.close()
    return simple, active, raw


def pair(values):
    if not len(values):
        return np.nan
    keep = np.isfinite(values)
    return values[keep].mean() if keep.any() else np.nan


def probability(y, selected, prior, weight):
    part = y[selected]
    return (weight * prior + np.nansum(part, axis=0)) / (
        weight + np.isfinite(part).sum(axis=0)
    )


def errors(y, flag, others, fold):
    output = np.full((len(y), 4), np.nan)
    for k in range(4):
        tr = (fold != k) & (flag != -1) & np.isfinite(y).any(axis=1)
        if set(flag[tr]) != {0, 1}:
            continue
        recipe = probability(y, tr, 0.5, 2)
        lookup = {}
        for own, other in product(range(2), repeat=2):
            subset = tr & (others == other)
            parent = probability(y, subset, recipe, 4)
            lookup[own, other] = np.array(
                [
                    recipe,
                    probability(y, tr & (flag == own), recipe, 4),
                    parent,
                    probability(y, subset & (flag == own), parent, 4),
                ]
            )
        for person in np.where((fold == k) & (flag != -1))[0]:
            valid = np.isfinite(y[person])
            if valid.any():
                assert others[person] in (0, 1)
                preds = lookup[flag[person], others[person]][:, valid]
                output[person] = np.mean((preds - y[person, valid]) ** 2, axis=1)
    return output


def verify_grid(path, out):
    simple, physical, raw = records(path)
    rows = []
    for f in sorted(out.glob("phases_*.tsv")):
        with f.open() as src:
            rows.extend(csv.DictReader(src, delimiter="\t"))
    assert [int(r["phase"]) for r in rows] == list(range(55205, 60205))
    assert len({r["question"] for r in rows}) == 5000
    summary = json.loads((out / "summary.json").read_text())
    cache = {}
    checked = checks = 0
    for offset, (item, strict, target, method, window) in enumerate(
        product(range(5), range(2), range(5), range(5), range(4))
    ):
        ids, matrix = raw[method]
        key = (method, item, strict)
        if key not in cache:
            flags = []
            other = []
            repeats = []

            def success(code):
                return (
                    code == "Identified_Exact_Unique"
                    if strict
                    else code.startswith("Identified_Exact_")
                )

            for person in ids:
                same = [success(x) for a, x in simple[person] if a == ATTR[item]]
                diff = [success(x) for a, x in simple[person] if a != ATTR[item]]
                flags.append(int(same[0]) if same else -1)
                other.append(int(2 * sum(diff) >= len(diff)) if diff else -1)
                repeats.append(len(same))
            cache[key] = np.array(flags), np.array(other), np.array(repeats)
        flag, other, repeats = cache[key]
        fold = np.array([(int(p.split("_")[1]) - 1) % 4 for p in ids])
        y = matrix[:, :, target, window]
        pos = physical[:, target, window]
        positive, negative = (np.array([pair(a[m]) for a in y]) for m in (pos, ~pos))
        measured = [positive, negative, positive - negative]
        loss = errors(y, flag, other, fold)
        for node, r in enumerate(rows[offset * 5 : offset * 5 + 5]):
            assert (
                r["cue"],
                r["target"],
                r["recognition"],
                r["method"],
                r["window"],
                int(r["node"]),
            ) == (
                ATTR[item],
                ATTR[target],
                ("exact-mentioned", "exact-only")[strict],
                METHOD[method],
                WINDOW[window],
                node + 1,
            )
            assert (int(r["recipes_present"]), int(r["recipes_absent"])) == (
                int(pos.sum()),
                int((~pos).sum()),
            )
            for k in [-1, 0, 1, 2, 3]:
                subset = (flag != -1) if k == -1 else ((flag != -1) & (fold == k))
                if node < 3:
                    v = measured[node]
                    subset &= np.isfinite(v)
                    a, b = [pair(v[subset & (flag == f)]) for f in (1, 0)]
                else:
                    j = (node - 3) * 2
                    subset &= np.isfinite(loss[:, j])
                    a, b = [pair(loss[subset, i]) for i in (j, j + 1)]
                n1, n0 = [int(np.sum(subset & (flag == f))) for f in (1, 0)]
                supported = np.isfinite(a) and np.isfinite(b)
                if k == -1:
                    check_value(r["component_a"], a if supported else None)
                    check_value(r["component_b"], b if supported else None)
                    check_value(r["estimate"], a - b)
                    assert (int(r["n_rec"]), int(r["n_other"])) == (n1, n0)
                    if supported:
                        x0, y0, z0 = [float(r["sphere_" + axis]) for axis in "xyz"]
                        check_value(x0 / (1 - z0), a)
                        check_value(y0 / (1 - z0), b)
                        check_value(x0 * x0 + y0 * y0 + z0 * z0, 1)
                    else:
                        assert all(r["sphere_" + axis] == "NA" for axis in "xyz")
                    status = (
                        "unsupported"
                        if not supported
                        else (
                            "tie"
                            if abs(a - b) <= 1e-12
                            else ("positive" if a > b else "negative")
                        )
                    )
                    assert r["result"] == status
                    checked += int(supported)
                else:
                    check_value(r[f"fold{k+1}_estimate"], a - b)
                    assert (
                        int(r[f"fold{k+1}_n_rec"]),
                        int(r[f"fold{k+1}_n_other"]),
                    ) == (n1, n0)
                    checks += int(supported)
        if item == strict == target == window == 0 and method in (0, 3, 4):
            report = summary["panels"][METHOD[method]]
            for only_once in ([False, True] if method == 0 else [False]):
                subset = (repeats == 1) if only_once else (flag != -1)
                groups = [measured[2][subset & (flag == f)] for f in (1, 0)]
                ci = stats.ttest_ind(*groups, equal_var=False).confidence_interval()
                dest = summary["primary"]["once_only"] if only_once else report
                np.testing.assert_allclose(
                    [ci.low, ci.high], dest["interval"], atol=1e-12
                )
    assert (checked, checks) == (
        summary["supported_phases"],
        summary["supported_checks"],
    )
    print(
        f"Reconstructed 5,000 questions and 20,000 check slots from the raw workbook. {checked} pooled and {checks} fold results were estimable."
    )


def verify_companion(path, out):
    saved = json.loads((out / "companion.json").read_text())
    assert hashlib.sha256(path.read_bytes()).hexdigest() == saved["sha256"]
    w = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ids = [f"A{i}" for i in range(1, 69)]
    table = {r[0]: r for r in w["3.1 Salty sensitive group"].values if r[0] in ids}
    thresholds = {
        r[0]: r[13] for r in w["3.2 Recognition Threshold"].values if r[0] in ids
    }
    total = Counter()
    scores = []
    for p in ids:
        decisions = []
        for start in (1, 11, 21, 31):
            block = table[p][start : start + 8]
            for a, b in zip(block, block[1:]):
                if isinstance(a, (float, int)) and isinstance(b, (float, int)):
                    decisions.append(0.5 if abs(b - a) <= 1e-10 else int(b > a))
        scores.append(mean(decisions))
        total.update(decisions)
    w.close()
    assert [total[1], total[0.5], total[0]] == [
        saved[k] for k in ("correct", "ties", "reversed")
    ]
    x = np.array([thresholds[p] for p in ids])
    y = np.array(scores)
    check_value(saved["rho"], np.corrcoef(stats.rankdata(x), stats.rankdata(y))[0, 1])
    rng = np.random.default_rng(55205)
    bootstrap = []
    for _ in range(5000):
        index = rng.choice(len(ids), size=len(ids), replace=True)
        rx, ry = (stats.rankdata(z[index]) for z in (x, y))
        if rx.std() and ry.std():
            bootstrap.append(np.corrcoef(rx, ry)[0, 1])
    np.testing.assert_allclose(
        np.percentile(bootstrap, [2.5, 97.5]), saved["ci95"], atol=1e-12
    )
    assert len(bootstrap) == saved["defined_draws"]
    print(
        "Verified the independent 68-person companion, adjacent-pair counts, rank correlation and bootstrap interval."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("workbook", "zhang", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    verify_grid(args.workbook, args.output)
    verify_companion(args.zhang, args.output)

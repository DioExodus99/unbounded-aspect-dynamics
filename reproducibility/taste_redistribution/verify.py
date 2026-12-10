"""Independently reconstruct all aggregate records, forecast losses and unusual combinations."""

import argparse
import csv
import importlib.util
import json
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import numpy as np
import openpyxl
from scipy import stats

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "recognition_replay", HERE.parent / "taste_recognition/verify.py"
)
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
LABELS = previous.ATTR
RECIPES = previous.RECIPES


def physical(book):
    traces = defaultdict(dict)
    for recipe, time, label, value in list(book["Stimuli"].values)[1:]:
        if recipe in RECIPES and label in LABELS:
            traces[recipe, label][int(time)] = value
    pairs = {}
    for a, b in combinations(RECIPES, 2):
        channels = {}
        for label in LABELS:
            x, y = traces[a, label], traces[b, label]
            assert sorted(x) == sorted(y) == list(range(1, 31))
            changed = [i for i in sorted(x) if x[i] != y[i]]
            channels[label] = dict(
                totals=[sum(x.values()), sum(y.values())],
                first_ten=[
                    sum(x[i] for i in range(1, 11)),
                    sum(y[i] for i in range(1, 11)),
                ],
                changed_seconds=changed,
            )
        changed = [k for k, v in channels.items() if v["changed_seconds"]]
        shifted = [k for k in changed if len(set(channels[k]["totals"])) == 1]
        if shifted:
            pairs[a + "-" + b] = dict(
                channels=channels,
                changed=changed,
                redistributed=shifted,
                other_channels_fixed=len(changed) == 1,
            )
    return pairs


def check(x, y):
    if y is None:
        assert x in (None, "NA")
    else:
        np.testing.assert_allclose(float(x), y, atol=1e-11, rtol=0)


def predictive_losses(contingencies, reverse):
    total = sum(contingencies)
    predictions = []
    for cell in contingencies:
        train = total - cell
        test = cell
        if reverse:
            train, test = train.T, test.T
        n = train.sum()
        baseline = (train[:, 1].sum() + 1) / (n + 2)
        base = extra = 0.0
        for i, j in product(range(2), repeat=2):
            conditional = (train[i, 1] + 4 * baseline) / (train[i].sum() + 4)
            base += test[i, j] * (baseline - j) ** 2
            extra += test[i, j] * (conditional - j) ** 2
        predictions.append((base, extra))
    return np.array(predictions)


def verify_tables(path, out):
    simple, _, raw = previous.records(path)
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    pairs = physical(book)
    s = json.loads((out / "summary.json").read_text())
    assert s["pairs"] == pairs
    rows = []
    for f in sorted(out.glob("phases_*.tsv")):
        with f.open() as src:
            rows.extend(csv.DictReader(src, delimiter="\t"))
    assert [int(r["phase"]) for r in rows] == list(range(60205, 65205))
    assert len({r["question"] for r in rows}) == 5000
    for number, (pair, target, method, period) in enumerate(
        product(pairs, range(5), range(5), range(4))
    ):
        left, right = pair.split("-")
        ids, matrix = raw[method]
        a = matrix[:, RECIPES.index(left), target, period]
        b = matrix[:, RECIPES.index(right), target, period]
        valid = np.isfinite(a) & np.isfinite(b)
        a, b = a[valid].astype(int), b[valid].astype(int)
        people = np.array(ids)[valid]
        folds = np.array([(int(p.rsplit("_", 1)[1]) - 1) % 4 for p in people])
        tables = []
        for fold in range(4):
            table = np.zeros((2, 2), int)
            for x, y in zip(a[folds == fold], b[folds == fold]):
                table[x, y] += 1
            tables.append(table)
        forward = predictive_losses(tables, False)
        reverse = predictive_losses(tables, True)
        for k in (-1, 0, 1, 2, 3):
            tab = sum(tables) if k == -1 else tables[k]
            n = tab.sum()
            none, b_only, a_only, both = tab.flatten()
            group = np.ones(len(a), bool) if k == -1 else folds == k
            equal = a[group, None] == b[group][None, :]
            different = ~np.eye(n, dtype=bool)
            lv = forward.sum(axis=0) if k == -1 else forward[k]
            rv = reverse.sum(axis=0) if k == -1 else reverse[k]
            components = [
                (tab[:, 1].sum() / n, tab[1].sum() / n),
                (b_only / n, a_only / n),
                (np.diag(equal).mean(), equal[different].mean()),
                tuple(lv / n),
                tuple(rv / n),
            ]
            for node, ((v, w), row) in enumerate(
                zip(components, rows[5 * number : 5 * number + 5])
            ):
                delta = v + w if node == 1 else v - w
                if k >= 0:
                    check(row[f"fold{k+1}"], delta)
                    assert int(row[f"n{k+1}"]) == n
                else:
                    assert (
                        row["A"],
                        row["B"],
                        row["target"],
                        row["method"],
                        row["period"],
                        int(row["node"]),
                    ) == (
                        left,
                        right,
                        LABELS[target],
                        previous.METHOD[method],
                        previous.WINDOW[period],
                        node + 1,
                    )
                    assert [
                        int(row[key]) for key in ("neither", "only_B", "only_A", "both")
                    ] == tab.flatten().tolist()
                    assert int(row["people"]) == n
                    check(row["component_1"], v)
                    check(row["component_2"], w)
                    check(row["estimate"], delta)
                    x, y, z = [float(row["sphere_" + c]) for c in "xyz"]
                    check(x * x + y * y + z * z, 1)
                    check(x / (1 - z), v)
                    check(y / (1 - z), w)
        if pair == "S12-S13" and target == period == 0 and method in (0, 3, 4):
            panel = s["panels"][previous.METHOD[method]]
            assert sum(tables).tolist() == panel["table_A_rows_B_columns"]
            ci = stats.ttest_rel(b, a).confidence_interval()
            np.testing.assert_allclose(panel["ci95"], [ci.low, ci.high], atol=1e-12)
            if method == 0:
                d = b.mean() - a.mean()
                np.testing.assert_allclose(
                    s["completion_range"], [(d - 1) / 2, (d + 1) / 2]
                )
                splits = defaultdict(lambda: [0, 0, 0])
                for p, x, y in zip(people, a, b):
                    salt = [c for l, c in simple[p] if l == "Salty"]
                    name = (
                        "unexposed"
                        if not salt
                        else (
                            "named"
                            if salt[0].startswith("Identified_Exact_")
                            else "other"
                        )
                    )
                    splits[name] = list(np.array(splits[name]) + [1, x, y])
                for name, (n, x, y) in splits.items():
                    assert s["recognition_split"][name] == dict(
                        n=n, selected_A=x, selected_B=y
                    )
    assert s["supported_phases"] == len(rows) and s["supported_fold_checks"] == 4 * len(
        rows
    )
    verify_unusual(book, raw, out)
    book.close()
    print(
        "Verified 91 physical pair comparisons, 5,000 estimates, 20,000 participant-group checks, all spherical inverses, interval endpoints and all unusual counts."
    )


def salt_mint_periods(book, method, people):
    sheet = ("AEF-RATA", "TDS", "TCATA")[{0: 0, 3: 1, 4: 2}[method]]
    groups = defaultdict(list)
    for row in list(book[sheet].values)[1:]:
        if row[2] in ("S04", "S05"):
            groups[row[1], row[2]].append(row)
    found = {}
    for (p, recipe), rows in groups.items():
        if method == 0:
            found[p, recipe] = {
                label: {r[3] for r in rows if r[4] == label and r[5] and r[5] >= 1}
                for label in ("Salty", "Mint")
            }
        else:
            clock = [r[3] for r in rows]
            if (
                clock[-1] <= 0
                or clock != sorted(clock)
                or clock[0] != 0
                or rows[-1][4] != "STOP"
                or sum(r[4] == "STOP" for r in rows) != 1
            ):
                continue
            labels = {}
            for label in ("Salty", "Mint"):
                intervals = []
                state = False
                for i, r in enumerate(rows[:-1]):
                    if method == 3 or r[4] == label:
                        state = r[4] == label and r[5] == 1
                    if state:
                        intervals.append((clock[i], clock[i + 1]))
                selected = set()
                for j in range(3):
                    lo, hi = j * clock[-1] / 3, (j + 1) * clock[-1] / 3
                    duration = sum(
                        max(0, min(hi, end) - max(lo, start))
                        for start, end in intervals
                    )
                    if duration / (hi - lo) >= 0.2 - 1e-12:
                        selected.add(j)
                labels[label] = selected
            found[p, recipe] = labels
    return {
        p: [found[p, r] for r in ("S04", "S05")]
        for p in people
        if all((p, r) in found for r in ("S04", "S05"))
    }


def verify_unusual(book, raw, out):
    unusual = json.loads((out / "unusual.json").read_text())
    for m in (0, 3, 4):
        ids, mat = raw[m]
        a, b = mat[:, 11], mat[:, 12]
        mask = np.isfinite(a).all(axis=(1, 2)) & np.isfinite(b).all(axis=(1, 2))
        a, b = a[mask], b[mask]
        u = unusual[previous.METHOD[m]]
        counter = Counter(zip(a[:, 3, 3].astype(int), b[:, 2, 3].astype(int)))
        sw = u["swapped"]
        assert sw["n"] == len(a) and sw["table"] == dict(
            neither=counter[0, 0],
            only_left=counter[1, 0],
            only_right=counter[0, 1],
            both=counter[1, 1],
        )
        check(
            sw["random_match_expected_count"],
            sum(a[:, 3, 3]) * sum(b[:, 2, 3]) / len(b),
        )
        assert sw["programmed_counterparts"] == sum(
            bool(x[2, 3]) and bool(y[3, 3]) for x, y in zip(a, b)
        )
        credits = []
        for x, y in zip(a, b):
            ax = int(x[3, 3]) - int(x[2, 3])
            by = int(y[3, 3]) - int(y[2, 3])
            credits.append(1 if by > ax else 0 if by < ax else 0.5)
        rd = u["reader"]
        assert [rd[k] for k in ("n", "correct", "ties", "reversed")] == [
            len(credits),
            credits.count(1),
            credits.count(0.5),
            credits.count(0),
        ]
        check(rd["score"], sum(credits) / len(credits))
        ci = stats.ttest_1samp(credits, 0.5).confidence_interval()
        np.testing.assert_allclose(rd["ci95"], [ci.low, ci.high], atol=1e-12)
        for v in (False, True):
            cases = [(x, y) for x, y in zip(a, b) if x[0, 0] == y[0, 0] == v]
            f = sum(
                x[2, 0] == 1 and x[3, 0] == 0 and y[2, 0] == 0 and y[3, 0] == 1
                for x, y in cases
            )
            rev = sum(
                x[2, 0] == 0 and x[3, 0] == 1 and y[2, 0] == 1 and y[3, 0] == 0
                for x, y in cases
            )
            assert u["stable"][str(v).lower()] == dict(
                people=len(cases), forward=f, reverse=rev
            )
        pair = salt_mint_periods(book, m, ids)
        sets = defaultdict(set)
        for p, tastings in pair.items():
            for recipe, tasting in zip(("s04", "s05"), tastings):
                salt, mint = tasting["Salty"], tasting["Mint"]
                if salt:
                    sets["salt_any"].add(p)
                if mint:
                    sets["mint_any"].add(p)
                if salt and mint:
                    sets["same_tasting_either"].add(p)
                    sets[recipe if salt & mint else "disjoint_tasting_either"].add(p)
        sets["either"] = sets["s04"] | sets["s05"]
        sets["both"] = sets["s04"] & sets["s05"]
        sets["only_disjoint_people"] = sets["same_tasting_either"] - sets["either"]
        for key, value in u["undelivered"].items():
            assert value == (len(pair) if key == "n" else len(sets[key])), (
                m,
                key,
                value,
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workbook", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    verify_tables(args.workbook, args.output)

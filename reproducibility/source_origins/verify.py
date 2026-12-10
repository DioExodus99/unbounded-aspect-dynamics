"""Rebuild the released grid from the raw belief and stance columns without the analysis code."""
from collections import defaultdict
from csv import DictReader
from gzip import open as gzopen
from hashlib import sha256
from io import TextIOWrapper
from itertools import product
import json
from math import fsum
from pathlib import Path
import sys
from zipfile import ZipFile

DATA = Path(__file__).resolve().parents[2] / "results/assistant_comparison/source_origins"


def source(path):
    assert sha256(path.read_bytes()).hexdigest() == "85c2762b5ced9761f176132380b0e67207b8992272087b6667b5c1705c311a6c"
    with ZipFile(path) as archive:
        with archive.open("indycon-indi-1.CR.passed/data/clean/csv_version/all_data_clean.csv") as f:
            for row in DictReader(TextIOWrapper(f, encoding="utf-8-sig")):
                if row["consensus"] not in {"independent", "dependent"}:
                    continue
                p, q = int(row["pre"]), int(row["post"])
                assert row["side_A"] in {"pro", "con"}
                if row["side_A"] == "con":
                    p, q = 100-p, 100-q
                yield (int(row["participant"]), row["claim"], row["claim_type"], p, q-p,
                       int(row["session_number"]), float(row["trial_accuracy"]) == 1,
                       int(row["consensus"] == "dependent"))


def summarize(rows, direction, cutoff):
    def cells():
        return [[0, 0, 0], [0, 0, 0]]
    people, claims = defaultdict(cells), defaultdict(cells)
    for pid, claim, _, _, change, _, _, arm in rows:
        distance = change if direction == "toward" else -change
        for cell in (people[pid][arm], claims[claim][arm]):
            cell[0] += 1
            if distance >= cutoff:
                cell[1] += 1
                cell[2] += distance
    groups = {i: pair for i, pair in people.items() if all(c[0] for c in pair)}
    items = [pair for pair in claims.values() if all(c[0] for c in pair)]

    def mean_pairs(group, col):
        if group:
            return [fsum(pair[i][col] / pair[i][0] for pair in group)/len(group) for i in (0, 1)]

    signs = [a[1]*b[0]-b[1]*a[0] for a, b in groups.values()]
    wins = [sum(d > 0 for d in signs)/len(signs), sum(d < 0 for d in signs)/len(signs)] if signs else None
    losses = []
    for held in range(4):
        train = [p for i, p in groups.items() if (i-1)%4 != held]
        if not train:
            continue
        n = [sum(p[i][0] for p in train) for i in (0, 1)]
        h = [sum(p[i][1] for p in train) for i in (0, 1)]
        pooled = (1+sum(h))/(2+sum(n))
        rates = [(h[i]+4*pooled)/(n[i]+4) for i in (0, 1)]
        for j, pair in groups.items():
            if (j-1)%4 != held:
                continue
            def loss(pr):
                return sum((yes*(1-v)**2+(total-yes)*v**2)/total
                           for (total, yes, _), v in zip(pair, pr))/2
            losses.append([loss([pooled, pooled]), loss(rates)])
    brier = [fsum(v[j] for v in losses)/len(losses) for j in (0, 1)] if losses else None
    return [(mean_pairs(groups.values(), 1), len(groups)), (wins, len(groups)),
            (mean_pairs(items, 1), len(items)), (brier, len(losses)),
            (mean_pairs(groups.values(), 2), len(groups))]


def check(archive):
    raw = list(source(archive))
    files = sorted(DATA.glob("phases_*.tsv.gz"))
    assert len(files) == 20
    released = []
    for i, file in enumerate(files):
        with gzopen(file, "rt") as handle:
            batch = list(DictReader(handle, delimiter="\t"))
        lo = 80205 + i*250
        assert file.name == f"phases_{lo}_{lo+249}.tsv.gz"
        assert [int(r["phase"]) for r in batch] == list(range(lo, lo+250))
        released.extend(batch)
    errors = {"components": 0.0, "scores": 0.0, "omissions": 0.0, "sphere": 0.0}

    def equal(label, stored, expected, tol=2e-10):
        err = abs(float(stored) - expected)
        assert err <= tol, (label, stored, expected)
        errors[label] = max(errors[label], err)

    families = ["all", "Knowable Eyewitness", "Knowable Facts", "Unknowable Expert", "Unknowable Preference"]
    bands = [("all",0,100),("0–24",0,24),("25–49",25,49),("50–74",50,74),("75–100",75,100)]
    panels = ["pooled", "session 1", "session 2", "all stances identified"]
    off = supported = omits = sparse = 0
    minimum = len(raw)
    hitcounts = []
    for family, (band, low, high), cutoff, panel, direction in product(
            families, bands, [1,5,10,15,20], panels, ["toward","away"]):
        sample = [r for r in raw if (family == "all" or r[2] == family) and low <= r[3] <= high and
                  (panel == "pooled" or panel == f"session {r[5]}" or (panel == panels[3] and r[6]))]
        panelscores = [summarize(sample, direction, cutoff)]
        for f in range(4):
            panelscores.append(summarize((r for r in sample if (r[0]-1)%4 != f), direction, cutoff))
        root = 80205 + off
        if root == 80285:
            hitcounts = [[sum(r[4] >= 10 for r in sample if r[7] == arm),
                          sum(r[7] == arm for r in sample)] for arm in [0,1]]
        for node in range(5):
            row = released[off]
            assert [row[k] for k in ("claim","initial","threshold","panel","direction","node","parent")] == [
                family,band,str(cutoff),panel,direction,str(node+1),"design" if node == 0 else str(root)]
            (ab, n) = panelscores[0][node]
            assert n == int(row["n"])
            minimum = min(minimum, n)
            sparse += n < 5
            if ab is None:
                assert all(row[k] == "" for k in ("first","second","score","X","Y","Z"))
            else:
                supported += 1
                a,b = ab
                equal("components",row["first"],a)
                equal("components",row["second"],b)
                equal("scores",row["score"],a-b)
                x,y,z = (float(row[k]) for k in ("X","Y","Z"))
                equal("sphere",x*x+y*y+z*z,1)
                equal("sphere",x/(1-z),a)
                equal("sphere",y/(1-z),b)
            for f in range(4):
                values, count = panelscores[f+1][node]
                assert count == int(row[f"omit_{f}_n"])
                if values is None:
                    assert row[f"omit_{f}"] == ""
                else:
                    omits += 1
                    equal("omissions",row[f"omit_{f}"],values[0]-values[1])
            off += 1
    assert off == len(released) == len({r["question"] for r in released}) == 5000
    report = dict(phases=off, supported=supported, rows_with_fewer_than_five_units=sparse,
                  minimum_people_or_claims=minimum, supported_omit_checks=omits, total_omit_checks=4*off,
                  primary_hits_and_exposures_independent_then_shared=hitcounts, max_abs_difference=errors)
    (DATA / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)


if __name__ == "__main__":
    check(Path(sys.argv[1]))

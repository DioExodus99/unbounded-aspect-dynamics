"""Independent standard-library recount of the published predictions and geometry."""

import argparse
import csv
from itertools import combinations
import json
import math
from pathlib import Path


def table(folder, name):
    with (folder / (name + ".tsv")).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def sphere(p, scale):
    x, y = (v / scale for v in p)
    r = x * x + y * y
    return (2 * x / (1 + r), 2 * y / (1 + r), (r - 1) / (1 + r))


def angle(p, q):
    # Spherical chord from two planar readings under stereographic projection.
    chord_half = math.dist(p, q) / math.sqrt((1 + dot(p, p)) * (1 + dot(q, q)))
    return math.degrees(2 * math.asin(min(1.0, chord_half)))


def check(output):
    folder = output / "results/sphere_relations"
    params = {(p["target"], p["scale"]): p for p in json.loads((folder / "parameters.json").read_text())}
    assert len(params) == 12
    errors = {}
    forecasts = table(folder, "forecasts")
    unique = set()
    for r in forecasts:
        task, scale, name = r["target"], float(r["scale"]), r["model"]
        signature = (task, scale, name, int(r["observer"]))
        assert signature not in unique
        unique.add(signature)
        m = params[task, scale]
        assert m["source"] == r["source"] and m["source"][:-1] == task[:-1] and m["source"] != task
        x = [float(r["base_" + k]) for k in "ab"]
        y = [float(r["target_" + k]) for k in "ab"]
        centered = [v - s for v, s in zip(x, m["start"])]
        if name == "sphere":
            point = sphere(x, scale)
            rotated = [dot(row, point) for row in m["sphere"]]
            assert abs(dot(rotated, rotated) - 1) < 1e-11
            raw = [scale * v / (1 - rotated[2]) for v in rotated[:2]]
        elif name == "plane":
            raw = [dot(row, centered) + end for row, end in zip(m["plane"], m["end"])]
        elif name == "unchanged":
            raw = x
        elif name == "mean":
            raw = m["end"]
        else:
            assert name in ("translation", "shrinkage")
            factor = m["shrinkage"] if name == "shrinkage" else 1
            raw = [end + v * factor for v, end in zip(centered, m["end"])]
        predicted = [min(max(v, 0), 1) for v in raw]
        published = [float(r["pred_" + k]) for k in "ab"]
        assert math.dist(predicted, published) < 2e-10
        errors.setdefault((task, scale, name), []).extend((a - b) ** 2 for a, b in zip(predicted, y))
    assert len(unique) == 1764 and len(errors) == 72
    for r in table(folder, "scores"):
        e = errors[r["target"], float(r["scale"]), r["model"]]
        assert abs(100 * math.sqrt(sum(e) / len(e)) - float(r["rmse_pp"])) < 1e-8
    records = table(folder, "observers")
    assert [int(r["phase"]) for r in records] == list(range(1354, 1452))
    for g in table(folder, "geometry"):
        people = [r for r in records if r["target"] == g["target"]]
        points = lambda r, k: [float(r[k + "_" + dim]) for dim in "ab"]
        differences = [abs(angle(points(p, "base"), points(q, "base")) -
                           angle(points(p, "target"), points(q, "target"))) for p, q in combinations(people, 2)]
        assert len(differences) == int(g["pairs"])
        assert abs(sum(differences) / len(differences) - float(g["full_angle_change_deg"])) < 1e-8
    splits = table(folder, "splits")
    assert len({(r["target"], int(r["split"])) for r in splits}) == len(splits) == 1024
    pages = output / "notes/sphere_relations"
    assert {p.name for p in pages.glob("PHASE_*.md")} == {f"PHASE_{n}.md" for n in range(1354, 1454)}
    print("Verified 1,764 forecasts, 72 cohort/model scores, four full-data angle comparisons and 100 phase pages.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, nargs="?", default=Path(__file__).resolve().parents[2])
    check(parser.parse_args().output)

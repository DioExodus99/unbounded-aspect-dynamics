"""Score the frozen 3-D answers and perform algebraic and recoding checks."""
import argparse
import csv
import hashlib
import json
import random
from pathlib import Path

import numpy as np

from human import lift, masses, pool, rates
from memory import closest, world
from scenes import generate, write_tsv


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def classify(values):
    assert all(values)
    return "".join(pos if x > 0 else neg for x, pos, neg in zip(values, "RUF", "LDB"))


def scene_scores(seed, frozen, out):
    observed = read(frozen / "scenes.tsv")
    assert generate(seed) == [dict(row, scene=int(row["scene"])) for row in observed]
    answers = {r["scene"]: r for r in read(frozen / "session.tsv")}
    scored = []
    for group, scenes in (("session", observed), ("holdout", generate(seed + "/holdout"))):
        for row in scenes:
            delta = [int(b) - int(a) for a, b in zip(row["origin"].split(","), row["target"].split(","))]
            axes = [row[k] for k in ("right", "up", "forward")]
            signed = [delta["xyz".index(axis[1])] * (1 if axis[0] == "+" else -1) for axis in axes]
            basis = [[(int(axis == "+" + dim) - int(axis == "-" + dim)) for dim in "xyz"] for axis in axes]
            cartesian = [sum(v * d for v, d in zip(vector, delta)) for vector in basis]
            expected = classify(signed)
            assert classify(cartesian) == expected
            item = dict(group=group, scene=row["scene"], condition=row["condition"], expected=expected,
                        transform=classify(cartesian), fixed_world=classify(delta))
            if group == "session":
                item["assistant"] = answers[row["scene"]][row["condition"]]
                item["phase"] = 3393 + len(scored)
            else:
                item.update(assistant="NA", phase="NA")
            scored.append(item)
    for base, both, roll in zip(scored[::3], scored[1::3], scored[2::3]):
        side, up, front = base["expected"]
        assert both["expected"] == base["expected"]
        assert roll["expected"] == ("R" if up == "U" else "L") + ("D" if side == "R" else "U") + front
    write_tsv(out / "spatial.tsv", scored)
    return {g: {m: sum(r[m] == r["expected"] for r in scored if r["group"] == g)
                for m in (("assistant", "transform", "fixed_world") if g == "session" else ("transform", "fixed_world"))}
            for g in ("session", "holdout")}


def geometry():
    p = np.array([[i, j, 32-i-j] for i in range(33) for j in range(33-i)]) / 32
    q = p[::-1]
    h, k = np.sqrt(p), np.sqrt(q)
    stereo = lift(rates(p))
    inverse = masses(stereo[:, :2] / (1-stereo[:, 2, None]))
    check = dict(points=len(p), norm_error=float(np.abs((h*h).sum(axis=1)-1).max()),
                 inverse_error=float(np.abs(h*h-p).max()), stereo_inverse_error=float(np.abs(p-inverse).max()),
                 hellinger_error=float(np.abs(1-(h*k).sum(axis=1)-((h-k)**2).sum(axis=1)/2).max()))
    for key, value in check.items():
        if key != "points":
            assert value < 1e-12
    max_error = 0.0
    for t in np.linspace(0, 1, 65):
        pooled, _ = pool(p, q, t, "mass")
        assert np.all(pooled >= 0)
        max_error = max(max_error, float(abs(pooled.sum(axis=1)-1).max()))
    assert max_error < 1e-12
    check["pool_sum_error"] = max_error
    a, b = np.array([[0.8, 0.2, 0.0]]), np.array([[0.1, 0.1, 0.8]])
    examples = {name: pool(a, b, 0.5, name)[0][0].tolist() for name in ("flat", "stereo", "mass")}
    assert all(np.linalg.norm(np.array(examples[x])-examples[y]) > .01
               for x, y in (("flat", "mass"), ("flat", "stereo"), ("stereo", "mass")))
    check.update(example_inputs=[a[0].tolist(), b[0].tolist()], midpoint_examples=examples)
    return check


def recoding():
    perm = random.Random(3453).sample(range(256), 256)
    def recode(value):
        return sum(((value >> old) & 1) << new for new, old in enumerate(perm))
    comparisons = 0
    for block in range(16):
        raw, roles, states, _, order, tie = world(block, 0)
        code = [int.from_bytes(v, "big") for v in raw]
        bindings = [code[r] ^ code[128+s] for r, s in zip(roles[:16], states)]
        bundle = 0
        for bit in range(256):
            count = sum((v >> bit) & 1 for v in bindings)
            bundle |= (int(count > 8 or (count == 8 and ((tie >> bit) & 1))) << bit)
        probe = bundle ^ code[roles[0]] ^ sum(1 << b for b in order[:32])
        book = code[128:]
        d = [(probe ^ k).bit_count() for k in book]
        changed = [recode(k) for k in book]
        rp = recode(probe)
        assert d == [(rp ^ k).bit_count() for k in changed]
        assert closest(probe, book) == closest(rp, changed)
        # Direct signed dot product, computed without bit counting.
        for word, distance in zip(book, d):
            signed_dot = sum((1 if ((probe >> i) & 1) == ((word >> i) & 1) else -1) for i in range(256))
            assert signed_dot == 256 - 2*distance
        comparisons += len(book)
    return dict(recoded_worlds=16, unchanged_distances=comparisons, direct_signed_dots=comparisons)


def run(frozen, out):
    seed = (frozen / "scene_seed.txt").read_text().strip()
    assert hashlib.sha256(seed.encode()).hexdigest() == "694650a37e93bfc6f96b5ecd6ea01f0dbc4034aff3a70cffc0acb5c693b39336"
    report = dict(geometry=geometry(), recoding=recoding(), spatial=scene_scores(seed, frozen, out))
    (out / "controls.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(report["spatial"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frozen", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    run(args.frozen, args.out)

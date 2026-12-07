"""Generate original reference-frame vignettes. No model or human data required."""
import argparse
import csv
import hashlib
from pathlib import Path
import random

HEADINGS = {"N": (0, 1), "E": (1, 0), "S": (0, -1), "W": (-1, 0)}


def make(seed, count=12):
    rng = random.Random(seed)
    scenes = []
    for n in range(count):
        kind = n % 3
        while True:
            hx = rng.choice(list(HEADINGS))
            ax, ay, tx, ty = rng.choices(range(-3, 4), k=4)
            if kind == 0:
                bx, by, hy = ax, ay, {"N":"S","E":"W","S":"N","W":"E"}[hx]
            else:
                bx, by = rng.choices(range(-3, 4), k=2)
                hy = hx if kind == 1 else rng.choice([v for v in HEADINGS if v != hx])
                if (ax, ay) == (bx, by):
                    continue
            if tx not in (ax, bx) and ty not in (ay, by):
                break
        scenes.append(dict(scene=n+1, kind=("turn", "move", "move_turn")[kind],
                           ax=ax, ay=ay, ah=hx, bx=bx, by=by, bh=hy, tx=tx, ty=ty))
    return scenes


def write_tsv(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("seed", type=Path)
    p.add_argument("output", type=Path)
    opt = p.parse_args()
    seed = opt.seed.read_text().strip()
    write_tsv(opt.output, make(seed))
    print("Seed SHA-256", hashlib.sha256(seed.encode()).hexdigest())

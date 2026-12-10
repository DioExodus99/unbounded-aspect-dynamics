"""Build matched, name-swapped stories and an answer key from a reproducible seed."""
import argparse
import csv
import hashlib
from itertools import product
from pathlib import Path
import random


def write(path, fields, rows):
    with path.open("w") as f:
        out = csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow(fields)
        out.writerows(rows)


def make(seedfile, folder):
    folder.mkdir(parents=True, exist_ok=True)
    seed = bytes.fromhex(seedfile.read_text().strip())
    rng = random.Random(int.from_bytes(seed, "big"))
    motifs = (("M", "T"), ("MT", "M"), ("T", "-"))
    swap = {"M":"T", "T":"M", "MT":"MT", "-":"-"}
    rows = []
    for pair, (start, flip1, flip2, motif) in enumerate(product(range(2), range(2), range(2), motifs), 1):
        first, second = start ^ flip1, start ^ flip1 ^ flip2
        for twin in (0, 1):
            w1, w2 = tuple(swap[x] for x in motif) if twin else motif
            rows.append((pair, twin, *("LR"[x] for x in (start,first,second)), w1, w2))
    rng.shuffle(rows)
    public, key = [], []
    for i, (pair, twin, start, first, second, w1, w2) in enumerate(rows, 1):
        label = f"S{i:02d}"
        public.append((label, start, first, w1, second, w2, "[closed] [closed]"))
        answers = [second if who in w2 else first if who in w1 else start for who in "MT"]
        key.append((label, pair, twin, *answers))
    write(folder / "stories.tsv", ("id","start_both","check1","present1","check2","present2","final"), public)
    write(folder / "key.tsv", ("id","pair","twin","mira","teo"), key)
    return hashlib.sha256(seed).hexdigest()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("seed", type=Path)
    ap.add_argument("folder", type=Path)
    a = ap.parse_args()
    print(make(a.seed, a.folder))

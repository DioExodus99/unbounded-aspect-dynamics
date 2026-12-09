"""Registered questions and tabular interchange for the first-snapshot study."""
import csv
import gzip
import io
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results/first_snapshot"
FIRST = 29173
REGIONS = ("cone", "shell")
TARGETS = ("turnover", "exit")
FEATURES = {
    "outer": "farther from the ion than the median starting member",
    "facing": "within about 41 degrees of the starting chloride direction (cosine at least 0.75)",
    "dipole": "outward water bisector with radial cosine at least 0.60",
    "neighbor": "another water oxygen within 0.285 nm",
    "tilt": "radial OH cosines differing by at least 0.40",
}
CONTEXTS = {
    "count": "starting regional occupancy alone",
    "salt": "occupancy and nearest chloride within 0.55 nm",
    "protein": "occupancy and a protein heavy atom within 0.60 nm of the ion",
    "spread": "occupancy and regional mean ion–water distance above 0.26 nm",
    "alignment": "occupancy and regional mean radial unit-vector magnitude above 0.50",
}
NODES = (
    "Does adding this clue to the ordinary forecast reduce Brier error in each later time window?",
    "Does the fitted clue rank departing cases above other waters around the very same starting ion and time?",
    "Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?",
    "Does the ordinary clue improve forecasts when each test ion is excluded from fitting?",
    "Can a forecast trained on the other ion species gain from the clue on this species?",
)
SLOTS = ("root", "ranking", "geometry", "unseen_ions", "cross_species")
PARENTS = (None, 0, 0, 1, 2)
PERSP = ("Who", "What", "Where", "Why", "When", "How", "If", "Can")


def manifest():
    rows = []
    for i, (ion, step, region, target, feat, ctx) in enumerate(product(
            ("Na", "K"), (1, 2, 4), REGIONS, TARGETS, FEATURES, CONTEXTS)):
        root = FIRST + 5*i
        event = "absent with a new water present" if target == "turnover" else "absent at the endpoint"
        setting = f"{ion}, {step*50} ps, {region}, original water {event}, clue {FEATURES[feat]}, baseline {CONTEXTS[ctx]}"
        for j, question in enumerate(NODES):
            rows.append(dict(phase=root+j, tree=root, parent=root+PARENTS[j] if j else 23473,
                             slot=SLOTS[j], species=ion, horizon_ps=step*50, region=region,
                             target=target, feature=feat, context=ctx, question=f"{setting}. {question}"))
    assert len(rows) == len({r["question"] for r in rows}) == 3000
    return rows


def write(path, rows):
    rows = iter(rows)
    first = next(rows)
    raw = path.open("wb")
    with raw:
        stream = gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) if path.suffix==".gz" else raw
        with io.TextIOWrapper(stream, encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=first, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerow(first)
            w.writerows(rows)


def read(path):
    with (gzip.open(path, "rt", encoding="utf-8") if path.suffix==".gz" else path.open()) as f:
        return list(csv.DictReader(f, delimiter="\t"))


if __name__=="__main__":
    write(HERE / "registered.tsv.gz", manifest())

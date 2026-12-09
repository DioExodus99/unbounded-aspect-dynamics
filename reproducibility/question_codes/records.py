"""Read pinned scientific data and audit every file in the previous public snapshot."""
import csv
import gzip
import hashlib
import io
from pathlib import Path
import subprocess
from urllib.request import urlopen

BASE = "be0e59a5ca4c3ba1a18ffc41ab533a370ee27ec6"
ROOT = Path(__file__).resolve().parents[2]
SOURCE = {
    "plant.csv": (
        "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/datasets/PlantGrowth.csv",
        "d1738e182d566ed045ce9a492671fc8f793ea33f42aaaa5b499b18e9438ee7fc"),
    "loom.csv": (
        "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/datasets/warpbreaks.csv",
        "82c0482e94a5652b733f38c8fe6fbd18a062d761c4d71137fda63501a934a73f"),
    "beethoven.tsv": (
        "https://raw.githubusercontent.com/DCMLab/ABC/b6b7d38500bacb30c81db7e09d8790df1a2edd46/metadata.tsv",
        "865d82abb76b5b30570b07d39f0abae901b6b490adbfa710f1124a427fd416fc"),
    "wdbc.csv": (
        "https://raw.githubusercontent.com/scikit-learn/scikit-learn/1.8.0/sklearn/datasets/data/breast_cancer.csv",
        "fed3eb72d0575ef6192293f5093c6e801b1476b577d0386bf4455504522172ed"),
}


def save(path, rows):
    buff = io.StringIO(newline="")
    w = csv.DictWriter(buff, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    raw = buff.getvalue().encode()
    path.write_bytes(gzip.compress(raw, mtime=0) if path.suffix == ".gz" else raw)


def acquire(folder):
    folder.mkdir(exist_ok=True, parents=True)
    for filename, (url, digest) in SOURCE.items():
        p = folder/filename
        data = p.read_bytes() if p.exists() else urlopen(url, timeout=40).read()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError("Unexpected source hash for " + filename)
        if not p.exists():
            p.write_bytes(data)


def inventory():
    raw = subprocess.check_output(["git", "-C", str(ROOT), "ls-tree", "-r", "-z", BASE])
    entries = []
    for row in raw.split(b"\0"):
        if row:
            attr, name = row.split(b"\t", 1)
            mode, kind, sha = attr.decode().split()
            if kind != "blob":
                raise ValueError("Non-blob entry " + name.decode())
            entries.append((name.decode(), sha, mode))
    # Read the immutable Git objects, independent of changes in the working tree.
    hashes = list(dict.fromkeys(sha for _,sha,_ in entries))
    result = subprocess.check_output(["git", "-C", str(ROOT), "cat-file", "--batch"],
                                     input="".join(h+"\n" for h in hashes).encode())
    source = io.BytesIO(result)
    info = {}
    for sha in hashes:
        actual, kind, length = source.readline().decode().split()
        assert actual == sha and kind == "blob"
        data = source.read(int(length))
        assert source.read(1) == b"\n"
        assert hashlib.sha1(b"blob "+length.encode()+b"\0"+data).hexdigest() == sha
        info[sha] = (len(data), data.count(b"\n"), data.count(b"\0"), hashlib.sha256(data).hexdigest())
    assert not source.read()
    rows = []
    for path, sha, mode in entries:
        size, lf, zeros, digest = info[sha]
        rows.append(dict(path=path, mode=mode, suffix=Path(path).suffix or "(none)", bytes=size,
                         newline_bytes=lf, zero_bytes=zeros, git_blob=sha, sha256=digest))
    return rows


def scientific_rows(folder):
    with (ROOT/"results/focal_view/phases.tsv").open() as f:
        old = list(csv.DictReader(f, delimiter="\t"))
    sheets = {}
    for name, branch, field, tolerance in (("sodium", "ion", "distance", "0.25"),
                                         ("vision", "human", "peer", "0.02")):
        sheets[name] = ([(r["phase"], r[field], r["y"]) for r in old if r["branch"] == branch], tolerance)
    for name, filename, value, label, tolerance in (
        ("plants", "plant.csv", "weight", "group", "0.1"),
        ("weaving", "loom.csv", "breaks", "wool", "2"),
        ("music", "beethoven.tsv", "last_mc", "annotated_key", "4")):
        with (folder/filename).open() as f:
            rs = list(csv.DictReader(f, delimiter="\t" if name=="music" else ","))
        assert all(r[value] and r[label] for r in rs)
        sheets[name] = ([(r.get("piece") or r["rownames"], r[value], r[label]) for r in rs], tolerance)
    with (folder/"wdbc.csv").open() as f:
        rows = csv.reader(f)
        header = next(rows)
        data = [(str(i), r[0], header[2+int(r[-1])]) for i,r in enumerate(rows,1)]
    assert len(data) == int(header[0])
    sheets["diagnostic_records"] = (data, "0.5")
    return sheets, old

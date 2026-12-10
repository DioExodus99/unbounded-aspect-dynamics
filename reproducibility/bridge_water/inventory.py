"""Verify every tracked blob at the pre-study snapshot and inspect archive contents."""
import csv
import gzip
import hashlib
import io
import subprocess
import tarfile
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "48c8b695570e416c9794fba2e514f9d4a613efc3"
OUT = ROOT / "results/bridge_water"


def main():
    tree = subprocess.check_output(["git", "ls-tree", "-rz", BASE], cwd=ROOT)
    records = []
    counts = Counter()
    with subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as git:
        for entry in tree.split(b"\x00")[:-1]:
            descriptor, raw_name = entry.split(b"\t", 1)
            _, kind, object_id = descriptor.split()
            assert kind == b"blob"
            name = raw_name.decode()
            git.stdin.write(object_id+b"\n")
            git.stdin.flush()
            sha, typ, length = git.stdout.readline().split()
            data = git.stdout.read(int(length))
            assert git.stdout.read(1) == b"\n" and sha == object_id and typ == b"blob"
            assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\x00"+data).hexdigest() == sha.decode()
            members = ""
            if name.endswith(".zip"):
                with zipfile.ZipFile(io.BytesIO(data)) as z:
                    assert z.testzip() is None
                    members = len(z.namelist())
            elif name.endswith((".tar.xz", ".tar.gz")):
                with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as tar:
                    files = [m for m in tar if m.isfile()]
                    for m in files:
                        assert len(tar.extractfile(m).read()) == m.size
                    members = len(files)
            elif name.endswith(".gz"):
                gzip.decompress(data)
            section = name.split("/", 1)[0] if "/" in name else "root"
            counts[section] += 1
            records.append((name, section, len(data), sha.decode(), hashlib.sha256(data).hexdigest(), members))
        git.stdin.close()
        assert git.wait() == 0
    with (OUT/"input_inventory.tsv.gz").open("wb") as raw:
        with gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as gz:
            with io.TextIOWrapper(gz, encoding="utf8", newline="") as wrap:
                writer = csv.writer(wrap, delimiter="\t", lineterminator="\n")
                writer.writerow(("path", "section", "bytes", "git_blob", "sha256", "archive_members"))
                writer.writerows(records)
    print(len(records), "tracked files", sum(row[2] for row in records), "bytes", counts)


if __name__ == "__main__":
    main()

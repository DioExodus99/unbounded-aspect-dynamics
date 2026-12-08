"""Verify assignment counts, integrity, provenance boundaries, and the complete download."""
import argparse
from collections import Counter
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import zipfile


def verify(root):
    def read(p):
        with p.open() as f:return list(csv.DictReader(f,delimiter="\t"))
    for line in (root/"SHA256SUMS").read_text().splitlines():
        digest,name=line.split("  ",1)
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
    meta=json.loads((root/"snapshot.json").read_text())
    counts=Counter();membership=Counter();ids=set();rows=[]
    names={r["family_id"]:r for r in read(root/"families.tsv")}
    for part in read(root/"parts.tsv"):
        with gzip.open(root/part["file"],"rt") as f:chunk=list(csv.DictReader(f,delimiter="\t"))
        assert len(chunk)==int(part["rows"])
        assert chunk[0]["record"]==part["first_record"] and chunk[-1]["record"]==part["last_record"]
        for r in chunk:
            key=(r["source"],r["record"]);assert key not in ids;ids.add(key)
            assert r["parent_cluster"]=="unassigned"
            membership.update(r["named_families"].split("|"));counts[r["source"],r["chemical_family"]]+=1
        rows.extend(chunk)
    assert len(ids)==meta["indexed_records"] and len(names)==meta["named_families"]
    assert set(membership)==set(names)
    assert all(int(names[k]["source_record_memberships"])==v for k,v in membership.items())
    for d in read(root/"designations.tsv"):
        assert counts["ChEBI",d["group_id"]]==int(d["chebi_records"])
        assert counts["NIST ASD",d["group_id"]]==int(d["nist_records"])
    with zipfile.ZipFile(root/"ion-family-register.zip") as z:
        assert z.testzip() is None
        with z.open("ion-assignments.tsv") as f:
            combined=list(csv.DictReader(io.TextIOWrapper(f,encoding="utf-8"),delimiter="\t"))
        assert len(combined)==len(rows)
        for r,c in zip(rows,combined):
            assert all(c[k]==r[k] for k in r)
            assert c["named_family_labels"]==" | ".join(names[k]["published_or_assigned_name"] for k in r["named_families"].split("|"))
    print(f"Verified {len(ids):,} distinct source records and {len(names):,} named groupings, all published memberships, and the complete ZIP.")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("directory",type=Path,nargs="?",default=Path(__file__).resolve().parents[2]/"results/ion_registry")
    verify(ap.parse_args().directory)

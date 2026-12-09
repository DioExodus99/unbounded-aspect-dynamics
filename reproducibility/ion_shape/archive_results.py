"""Package and verify every Git-tracked result file in the public pre-study snapshot."""
import argparse
import hashlib
import io
import json
import lzma
from pathlib import Path
import subprocess
import tarfile

REV = "f043c4fe33b5cf33c7c5eedb39d757886d6ad731"


def main(repo, out):
    out.mkdir(exist_ok=True, parents=True)
    entries = subprocess.check_output(["git","-C",str(repo),"ls-tree","-rz",REV,"--","results/"]).split(b"\0")
    tree = {}
    for entry in filter(None, entries):
        meta, name = entry.split(b"\t",1)
        mode, kind, sha = meta.decode().split()
        assert mode == "100644" and kind == "blob"
        tree[name.decode()] = sha
    tar = subprocess.check_output(["git","-C",str(repo),"archive","--format=tar",REV,"results/"])
    archive = out/"research_results_through_19167.tar.xz"
    archive.write_bytes(lzma.compress(tar,preset=6))
    source_bytes = 0
    checked = set()
    with tarfile.open(archive, "r:xz") as stream:
        for member in stream:
            if member.isdir():
                continue
            assert member.isreg() and member.name not in checked
            raw = stream.extractfile(member).read()
            blob = hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
            assert blob == tree[member.name]
            source_bytes += len(raw)
            checked.add(member.name)
    assert checked == set(tree)
    target = archive.stat().st_size
    result = dict(commit=REV, scope="all tracked results/ files at this revision", files=len(checked),
                  source_file_bytes=source_bytes, tar_bytes=len(tar), archive_bytes=target,
                  archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),
                  fraction_saved_vs_source_bytes=1-target/source_bytes)
    (out/"research_archive.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo",type=Path)
    p.add_argument("out",type=Path)
    args=p.parse_args()
    main(args.repo,args.out)

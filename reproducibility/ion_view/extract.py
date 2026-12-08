"""Extract enough deposited coordinates to reproduce the registered site comparison."""
import argparse
import csv
import gzip
import hashlib
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
ENTRIES = ("3WGV", "3WGU", "4HQJ", "8JBK")
LANDMARKS = {327: ("GLU", ("OE1", "OE2")), 776: ("ASN", ("OD1",)), 926: ("ASP", ("OD1", "OD2"))}


def in_segments(resid):
    return 310 <= resid <= 340 or 760 <= resid <= 810 or 910 <= resid <= 935


def extract(local, out):
    out.mkdir(parents=True, exist_ok=True)
    with (out / "atoms.tsv").open("w") as atoms, (out / "sources.tsv").open("w") as sources:
        aw = csv.writer(atoms, delimiter="\t", lineterminator="\n")
        sw = csv.writer(sources, delimiter="\t", lineterminator="\n")
        aw.writerow("pdb chain resid residue atom x y z".split())
        sw.writerow("pdb source_url sha256_uncompressed model_resolution_angstrom".split())
        for entry in ENTRIES:
            url = f"https://files.rcsb.org/download/{entry}.pdb.gz"
            if local:
                data = (local / f"{entry}.pdb").read_bytes()
            else:
                with urlopen(url, timeout=45) as response:
                    data = gzip.decompress(response.read())
            lines = data.decode("ascii").splitlines()
            resolution = next(line.split()[3] for line in lines if line.startswith("REMARK   2 RESOLUTION."))
            sw.writerow((entry, url, hashlib.sha256(data).hexdigest(), resolution))
            # These four entries are single-model structures. Reject ambiguous alternate
            # copies of a retained atom rather than combining conformers silently.
            seen = set()
            for line in lines:
                record, chain = line[:6].strip(), line[21:22]
                if record not in ("ATOM", "HETATM") or chain not in ("A", "C"):
                    continue
                resid = int(line[22:26])
                residue, atom = line[17:20].strip(), line[12:16].strip()
                is_landmark = resid in LANDMARKS and residue == LANDMARKS[resid][0] and atom in LANDMARKS[resid][1]
                is_backbone = atom == "CA" and in_segments(resid)
                is_na = residue == "NA" and line[76:78].strip() == "NA"
                if not ((record == "ATOM" and (is_landmark or is_backbone)) or (record == "HETATM" and is_na)):
                    continue
                key = chain, resid, residue, atom
                if key in seen or line[26] != " ":
                    raise ValueError(f"Ambiguous atom in {entry}: {key}")
                seen.add(key)
                aw.writerow((entry, *key, *(line[start:start+8].strip() for start in (30, 38, 46))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdb-dir", type=Path, help="Folder of uncompressed PDB files. Default downloads from RCSB.")
    parser.add_argument("--out", type=Path, default=HERE / "inputs")
    args = parser.parse_args()
    extract(args.pdb_dir, args.out)

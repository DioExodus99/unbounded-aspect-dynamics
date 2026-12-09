"""Build de-identified, paired-window spectral fractions from two original DREAM deposits."""
import argparse
import gzip
import hashlib
import io
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reproducibility"))
from prepare_perspective_eeg import features, waveforms

LENGTHS = (2, 4, 8, 12, 20)
SITES = ("O1", "C3", "eye")
OUT = ROOT / "results/dream_probe"
ARCHIVES = {
    "oudiette": "238450b2ad7653d6b82ab2b30ae0f3a150dde75ec4fbbded93b5fee99e58a0e6",
    "turku": "558f11a38b9548033842717e1d21a6404806e7aa280f4fccb18bbaea00a76500",
}


def write_gzip(frame, path):
    with path.open("wb") as stream, gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as gz:
        gz.write(frame.to_csv(sep="\t", index=False, float_format="%.10g", na_rep="NA").encode())


def check_archive(path, study):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != ARCHIVES[study]:
            raise ValueError(f"Incorrect archive for {study}")


def turku_waveforms(data):
    # Turku v1 uses EDF 1-second records, equal sampling rates and physical units of µV.
    hdr = data[:256]
    ns = int(hdr[252:256])
    offset = 256
    fields = []
    for width in (16, 80, 8, 8, 8, 8, 8, 80, 8, 32):
        fields.append([data[offset+i*width:offset+(i+1)*width].decode("latin1").strip() for i in range(ns)])
        offset += width * ns
    labels, _, units, pmin, pmax, dmin, dmax, _, counts, _ = fields
    counts = np.asarray(counts, dtype=int)
    assert offset == int(hdr[184:192]) and np.all(counts == counts[0]) and float(hdr[244:252]) == 1
    hz = int(counts[0])
    raw = np.frombuffer(data, offset=offset, dtype="<i2").reshape(int(hdr[236:244]), ns, hz)
    out = {}
    for key, name in (("O1", "O1"), ("C3", "C3"), ("eye", "EOG-HL")):
        j = labels.index(name)
        assert units[j] == "uV"
        scale = (float(pmax[j])-float(pmin[j])) / (float(dmax[j])-float(dmin[j]))
        out[key] = (raw[:, j].reshape(-1).astype(float) - float(dmin[j])) * scale + float(pmin[j])
    return out, hz


def process(study, source, load_file):
    df = pd.read_csv(io.BytesIO(source))
    assert df["Case ID"].is_unique and df.Filename.is_unique
    people = pd.factorize(df["Subject ID"], sort=True)[0] + 1
    features_out, inventory = [], []
    digest = hashlib.sha256(source)
    for i, record in df.iterrows():
        name = Path(record.Filename).name
        if not name.lower().endswith(".edf"):
            name += ".edf"
        stage = 5 if record["Last sleep stage"] == "REM" else int(record["Last sleep stage"])
        identity = dict(study=study, episode=i+1, person=int(people[i]), stage=stage, report=record.Experience)
        matching = "exact"
        if study == "turku":
            case = int(record["Case ID"])
            if case == 125:
                assert name == "case125_s26.edf"
                name, matching = "case125_s26..edf", "extra_dot"
            elif case == 132:
                assert name == "case123_s27.edf" and int(record["Subject ID"]) == 27
                name, matching = "case132_s27.edf", "case_and_subject"
            elif case == 133:
                assert name == "case133_s27.edf"
                inventory.append(dict(**identity, matching="no_match", all_windows_finite=False))
                continue
        data = load_file(name)
        digest.update(hashlib.sha256(data).digest())
        signals, hz = turku_waveforms(data) if study == "turku" else waveforms(data, study)
        assert hz == int(record["EEG sample rate"]) and min(len(signals[s]) for s in SITES) >= 42*hz
        rowset = []
        for length in LENGTHS:
            row = dict(**identity, length=length)
            for part, stop in (("early", length+2), ("late", 2)):
                for site in SITES:
                    signal = signals[site][-(stop+length)*hz:-stop*hz]
                    slow, alpha = features(signal, hz)
                    row[f"{site}_{part}_slow"] = slow
                    row[f"{site}_{part}_alpha"] = alpha
            rowset.append(row)
        good = np.isfinite([[v for k,v in r.items() if k.endswith(("_alpha","_slow"))] for r in rowset]).all()
        features_out.extend(rowset)
        inventory.append(dict(**identity, matching=matching, all_windows_finite=bool(good)))
    return features_out, inventory, digest.hexdigest()


def run(oudiette, turku_archive, turku_dir, out):
    out.mkdir(parents=True, exist_ok=True)
    check_archive(oudiette, "oudiette")
    check_archive(turku_archive, "turku")
    with ZipFile(oudiette) as z:
        names = {Path(n).name: n for n in z.namelist() if "__MACOSX" not in n and not n.endswith("/")}
        o = process("oudiette", z.read(names["Records.csv"]), lambda n: z.read(names[n]))
        odoc = z.read(names["ExperimentalDescription.txt"])
    files = {p.name:p for p in turku_dir.rglob("*") if p.is_file() and "__MACOSX" not in p.parts}
    t = process("turku", files["Records.csv"].read_bytes(), lambda n: files[n].read_bytes())
    tdoc = files["ExperimentalDescription.txt"].read_bytes()
    write_gzip(pd.DataFrame(o[0]+t[0]), out/"features.tsv.gz")
    pd.DataFrame(o[1]+t[1]).to_csv(out/"inventory.tsv",sep="\t",index=False,na_rep="NA",float_format="%.0f")
    pd.DataFrame([dict(study=s, archive_sha256=ARCHIVES[s], records_and_waveforms_sha256=d,
                       protocol_sha256=hashlib.sha256(doc).hexdigest())
                  for s,d,doc in (("oudiette",o[2],odoc),("turku",t[2],tdoc))]).to_csv(
        out/"sources.tsv",sep="\t",index=False)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("oudiette",type=Path)
    p.add_argument("turku_archive",type=Path)
    p.add_argument("turku_dir",type=Path,help="Directory containing the extracted Turku archive")
    p.add_argument("--out",type=Path,default=OUT)
    a = p.parse_args()
    run(a.oudiette,a.turku_archive,a.turku_dir,a.out)

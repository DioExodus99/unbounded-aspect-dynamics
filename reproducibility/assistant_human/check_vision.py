"""Check all image indices and reconstruct the published CIFAR-10H vote counts."""
import argparse
import csv
import hashlib
import io
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pyarrow.parquet as pq


def records(zip_file):
    with zip_file.open("cifar10h-raw.csv") as stream:
        yield from csv.DictReader(io.TextIOWrapper(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("raw_zip", type=Path)
    args = parser.parse_args()
    with args.raw_zip.open("rb") as f:
        assert hashlib.file_digest(f, "sha256").hexdigest() == "4b0283f9b2ae72a616eeb4a2a38474cc2a238eb041bfb8df5ead3a8a47f35aa3"
    labels = pq.read_table(args.source_dir / "cifar_test.parquet", columns=["label"])["label"].to_numpy()
    counts = np.zeros((len(labels),10), dtype=int)
    correct, total = Counter(), Counter()
    with ZipFile(args.raw_zip) as archive:
        for r in records(archive):
            if int(r["is_attn_check"]):
                person = r["annotator_id"]
                correct[person] += int(r["correct_guess"])
                total[person] += 1
        retained = {person for person in total if correct[person]/total[person] >= .75}
        for r in records(archive):
            if not int(r["is_attn_check"]):
                i = int(r["cifar10_test_test_idx"])
                assert 0 <= i < len(labels) and labels[i] == int(r["true_label"])
                if r["annotator_id"] in retained:
                    counts[i,int(r["chosen_label"])] += 1
    published = np.load(args.source_dir / "counts.npy", allow_pickle=False)
    assert np.array_equal(published, counts) and (counts.sum(axis=1)>0).all()
    print(f"{len(labels)} image labels aligned. All {counts.sum()} retained votes reproduced.")


if __name__ == "__main__":
    main()

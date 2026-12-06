"""Audit N2 dream-report coding in the entire Tononi Serial Awakenings v2 release."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
import zipfile
from pathlib import Path

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("metadata_zip", type=Path)
    path = parser.parse_args().metadata_zip
    if hashlib.md5(path.read_bytes()).hexdigest() != "1d5abb829c02a1da1126f38bea336212":
        raise ValueError("Expected Tononi Serial Awakenings v2 metadata archive, Figshare file 41599326")
    with zipfile.ZipFile(path) as z:
        content = z.read("Tononi Serial Awakenings/Records.csv").decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(content)))
    if any(r["Last sleep stage"] != "2" for r in rows):
        raise ValueError("Expected an N2-only release")
    counts = Counter(int(r["Experience"]) for r in rows)
    by_subject = defaultdict(set)
    for r in rows:
        by_subject[r["Subject ID"]].add(int(r["Experience"]))
    assert set(counts) == {0,1,2}
    print(json.dumps({"recordings":len(rows),"people":len(by_subject),"report_counts":counts,
                      "share_any_experience":(counts[1]+counts[2])/len(rows),
                      "share_recalled_content":counts[2]/len(rows),
                      "within_person_any_versus_none":sum(0 in v and bool(v & {1,2}) for v in by_subject.values()),
                      "within_person_content_versus_none":sum({0,2} <= v for v in by_subject.values()),
                      "within_person_all_three":sum({0,1,2} <= v for v in by_subject.values())},indent=2))

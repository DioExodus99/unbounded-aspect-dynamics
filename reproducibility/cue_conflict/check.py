"""Recount matches directly from the source CSVs and check all 300 phase rows."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import re
from statistics import mean
import subprocess

from displays import CATEGORIES, write_table


def table(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check(source, results):
    raw = source / "raw-data"
    subprocess.run(["git", "-C", str(source), "diff", "--quiet", "HEAD", "--",
                    "raw-data", "stimuli/style-transfer-preprocessed-512"], check=True)
    all_rows = table(results / "comparisons.tsv")
    assert sorted(int(r["phase"]) for r in all_rows) == list(range(953, 1253))
    benchmark = []
    for task, suffix in (("neutral", ""), ("shape", "-content-guessing"), ("texture", "-texture-guessing")):
        folder = raw / ("style-transfer-512-nomask" + suffix + "-experiment")
        selected = {r["file"]: r for r in all_rows if r["task"] == task}
        files = sorted(folder.glob("*_subject-*_session_1.csv"))
        by_image = {k: Counter() for k in selected}
        totals, image_counts = Counter(), Counter()
        for p in files:
            with p.open() as f:
                for trial in csv.DictReader(f):
                    filename = trial["imagename"].rsplit("_", 1)[-1]
                    shape, texture = re.fullmatch(r"([a-z]+)\d+-([a-z]+)\d+\.png", filename).groups()
                    if shape == texture:
                        continue
                    response = trial["object_response"]
                    kind = "shape" if response == shape else "texture" if response == texture else "timeout" if response == "na" else "other"
                    totals[kind] += 1
                    image_counts[filename] += 1
                    if filename in selected:
                        assert (shape, texture) == (selected[filename]["shape"], selected[filename]["texture"])
                        by_image[filename][response] += 1
        assert len(files) == 10 and len(image_counts) == 1200 and set(image_counts.values()) == {10}
        for k, counts in by_image.items():
            r = selected[k]
            assert sum(counts.values()) == int(r["human_n"]) == 10
            assert counts[r["assistant"]] == int(r["human_exact"])
            assert counts["na"] == int(r["timeout"])
            assert counts[r["shape"]] == int(r["human_shape"])
            assert counts[r["texture"]] == int(r["human_texture"])
            assert counts[r[r["target"]]] / 10 == float(r["right"])
            assert r["assistant"] in CATEGORIES and int(r["left"]) == int(r["assistant"] == r[r["target"]])
        benchmark.append(dict(task=task, conflict_images=len(image_counts), trials=sum(totals.values()),
                              shape=totals["shape"], texture=totals["texture"], other=totals["other"],
                              timeout=totals["timeout"]))
    write_table(results / "full_source_check.tsv", benchmark)
    paired = table(results / "within_image.tsv")
    assert len({r["file"] for r in paired}) == 100
    summary = []
    for order in ("all", "shape", "texture"):
        rows = [r for r in paired if order == "all" or r["directed_first"] == order]
        summary.append(dict(directed_first=order, images=len(rows),
            directed_shape=sum(r["shape_label"] == r["shape"] for r in rows),
            directed_texture=sum(r["texture_label"] == r["texture"] for r in rows),
            both=sum(int(r["both_correct"]) for r in rows), changed=sum(int(r["changed_label"]) for r in rows),
            recovered_new=sum(int(r["recovered_new_cue"]) for r in rows),
            human_shape_gain=mean(float(r["human_directed_shape"])-float(r["human_neutral_shape"]) for r in rows),
            human_texture_gain=mean(float(r["human_directed_texture"])-float(r["human_neutral_texture"]) for r in rows)))
    write_table(results / "paired_summary.tsv", summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("results", type=Path)
    args = parser.parse_args()
    check(args.source, args.results)

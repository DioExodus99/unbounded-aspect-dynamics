"""Descriptive repeat-rating check at each nominal dose in four water-control blocks."""
import csv
import gzip
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
with gzip.open(ROOT/"results/experience_bridge/taste.tsv.gz", "rt") as stream:
    ratings = {(int(r["person"]), int(r["level"]), int(r["block"])): float(r["log_rating"])
               for r in csv.DictReader(stream, delimiter="\t")
               if int(r["block"]) in (0, 2, 4, 6) and r["log_rating"]}
with (ROOT/"results/bridge_water/sensory_controls.tsv").open("w") as out:
    out.write("dose_label\tcomplete_people\tpeople_with_different_ratings\tmedian_within_person_range_log_units\n")
    for dose in range(1, 9):
        spreads = []
        for person in range(1, 69):
            values = [ratings.get((person,dose,block)) for block in (0,2,4,6)]
            if None not in values:
                spreads.append(max(values)-min(values))
        out.write(f"D{dose}\t{len(spreads)}\t{sum(x>0 for x in spreads)}\t{median(spreads):.12f}\n")

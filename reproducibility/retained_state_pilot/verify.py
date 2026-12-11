"""Audit the published decisions without importing the experiment's model or scorer."""
import csv
import gzip
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[2]/"results/assistant_comparison/retained_state_pilot"
summary=json.loads((DATA/"summary.json").read_text())
with gzip.open(DATA/"scores.tsv.gz","rt") as file:
    rows=list(csv.DictReader(file,delimiter="\t"))
assert len(rows)==3*576
for seed, result in summary.items():
    group=[r for r in rows if r["seed"]==seed]
    assert len(group)==result["trials_per_arm"]==576
    assert len({(r["filler"],r["event"],r["route"]) for r in group})==576
    for size in [9,10,11]:
        assert len({r["filler"] for r in group if len(r["filler"])==size})==48
    for r in group:
        assert int(r["true_bin"])==int(r["event"])^int(r["route"])
        assert r["true_symbol"]==r["event"] and len(r["filler"])==int(r["length"])
    for arm,stats in result["arms"].items():
        for i,out in enumerate(["bin","symbol"]):
            def hits(g):
                return sum(r[arm+"_"+out]==r["true_"+out] for r in g)
            assert hits(group)==stats["correct"][i]
            assert sum(r[arm+"_"+out]!=r["sham_"+out] for r in group)==stats["changed_from_sham"][i]
            for size,counts in stats["by_length"].items():
                assert hits(r for r in group if r["length"]==size)==counts[i]
    s=result["arms"]
    expected=(min(s["intact"]["correct"])>=.9*len(group)
              and s["intact"]["changed_from_sham"]==[0,0]
              and max(s["swap"]["correct"])<=.1*len(group)
              and s["blank"]["correct"]==[288,288])
    assert result["passed"]==expected
print("Checked all 1,728 matched cases and all four condition scores.")

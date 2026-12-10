"""Reproduce the story set, score the sealed response sheet and audit twin comparisons."""
import csv
import json
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from stories import make, write

DATA = Path(__file__).resolve().parents[2] / "results/assistant_comparison/witness_history"


def read(name):
    with (DATA / name).open() as f:
        return {r["id"]:r for r in csv.DictReader(f, delimiter="\t")}


def main():
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        assert make(DATA / "seed.txt", tmp) == "54ebb4f3d81f20d793e3cd2404307bd5b8ae2f56205a6ab6ea3d4c7130a6be25"
        for fn in ("stories.tsv", "key.tsv"):
            assert (tmp / fn).read_bytes() == (DATA / fn).read_bytes()
    stories, key, session = (read(n) for n in ("stories.tsv", "key.tsv", "session.tsv"))
    assert len(stories) == 48 and set(stories) == set(key) == set(session)
    scored, twins = [], defaultdict(list)
    counts = defaultdict(Counter)
    for sid, row in stories.items():
        start, loc1, loc2 = (row[k] for k in ("start_both","check1","check2"))
        a1, a2 = row["present1"], row["present2"]
        truth = key[sid]["mira"] + key[sid]["teo"]
        expected = {w:start for w in "MT"}
        for seen, location in ((a1, loc1), (a2, loc2)):
            for w in seen.replace("-",""):
                expected[w] = location
        preds = {"session":session[sid]["mira"]+session[sid]["teo"], "world":loc2*2, "start":start*2,
                 "recent":''.join(loc2 if w in a2 else start for w in "MT"),
                 "tracker":expected["M"]+expected["T"]}
        assert preds["tracker"] == truth
        diag = truth[0] != truth[1]
        twins[key[sid]["pair"]].append((sid,truth,preds["session"],(start,loc1,loc2,len(a1.strip("-")),len(a2.strip("-")))))
        for group in ("all", "opposite" if diag else "same"):
            c = counts[group]
            c["stories"] += 1
            for k, val in preds.items():
                c[k+"_named"] += sum(x == y for x,y in zip(val,truth))
                c[k+"_joint"] += val == truth
            # For equally likely name-swapped targets, the best erased classifier can choose one twin.
            c["erased_named_ceiling"] += 1 if diag else 2
        scored.append([sid,key[sid]["pair"],truth,int(diag),*preds.values()])
    swaps = []
    for pid, pair in twins.items():
        (u, a, ua, x),(v, b, va, y) = pair
        assert a == b[::-1] and x == y
        if a[0] != a[1]:
            swaps.append(ua==a and va==b and ua==va[::-1])
    assert len(twins)==24 and all(r["final"]=="[closed] [closed]" for r in stories.values())
    write(DATA / "scored.tsv",["id","pair","target_MT","opposite","session","world","start","recent","tracker"], scored)
    summary = {"panels":dict(counts),"opposite_twin_pairs":len(swaps),"swapped_both_correct":sum(swaps)}
    (DATA / "session_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()

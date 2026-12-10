"""Rebuild matched pairs and participant cross-tabs directly from worksheet cells."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
from math import isclose
from pathlib import Path

from openpyxl import load_workbook
from scipy.special import betaincinv

CHECKSUM = "446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3"
CHANNELS = ("Salty", "Sweet", "Acid", "Lemon", "Basil")


def verify(path, result):
    assert sha256(path.read_bytes()).hexdigest() == CHECKSUM
    source = load_workbook(path, read_only=True, data_only=True)
    traces = defaultdict(dict)
    for name, time, channel, value in list(source["Stimuli"].values)[1:]:
        if isinstance(name, str) and name[:1] == "S" and name[1:3].isdigit() and channel in CHANNELS:
            assert (time, channel) not in traces[name]
            traces[name][time, channel] = value
    names = [f"S{i:02d}" for i in range(1, 15)]
    keys = {(t,c) for t in range(1,31) for c in CHANNELS}
    assert all(set(traces[n]) == keys for n in names)
    selected = defaultdict(dict)
    for row in list(source["AEF-RATA"].values)[1:]:
        _, person, recipe, period, attr, score = row[:6]
        if recipe in traces and attr == "Salty" and period in ("A","F"):
            assert score in (None, 0, 1, 2, 3) and person not in selected[recipe,period]
            selected[recipe,period][person] = int(bool(score))
    source.close()
    retained = {}
    primary_members = set()
    for a,b in combinations(names,2):
        differences = [(t,c) for t,c in keys if traces[a][t,c] != traces[b][t,c]]
        channels = {c for _,c in differences}
        if "Salty" in channels:
            continue
        first_difference = min((t for t,_ in differences), default=None)
        prefix = 30 if first_difference is None else first_difference-1
        primary = prefix >= 7 and bool(channels)
        retained[a,b] = (prefix,first_difference,[c for c in CHANNELS if c in channels],primary)
        if primary:
            primary_members.update((a,b))
    assert result["total_distinct_pairs"] == len(list(combinations(names,2)))
    assert [tuple(x["pair"]) for x in result["retained_pairs"]] == list(retained)
    for x in result["retained_pairs"]:
        assert tuple(x[k] for k in ("start_match_seconds","first_different_second","other_channels_differing","primary")) == retained[tuple(x["pair"])]
    repeats = [[n,n+"_2"] for n in sorted(primary_members) if n+"_2" in traces]
    assert repeats == [x["pair"] for x in result["identical_recipe_repeats"]]
    assert all(traces[a] == traces[b] for a,b in repeats)

    for entry in result["retained_pairs"] + result["identical_recipe_repeats"]:
        a,b = entry["pair"]
        for period,label in (("A","beginning"),("F","finish")):
            u,v = selected[a,period],selected[b,period]
            n = len(u)
            assert n == 49 and u.keys() == v.keys()
            table = Counter((answer,v[person]) for person,answer in u.items())
            saved = entry["reports"][label]
            assert saved["n"] == n
            for key,state in (("neither",(0,0)),("first_only",(1,0)),("second_only",(0,1)),("both",(1,1))):
                assert saved[key] == table[state]
            discord = table[1,0]+table[0,1]
            assert saved["discordant"] == discord and saved["discordance_rate"] == discord/n
            assert saved["signed_difference"] == (table[0,1]-table[1,0])/n
            lo = 0.0 if discord == 0 else betaincinv(discord,n-discord+1,.025)
            hi = 1.0 if discord == n else betaincinv(discord+1,n-discord,.975)
            assert all(abs(x-y)<1e-10 for x,y in zip(saved["discordance_95"],[lo,hi]))
            x,y,z = saved["sphere_first_second"]
            assert isclose(x*x+y*y+z*z,1,abs_tol=1e-12)
            for actual,rate,coord in [(sum(u.values()),saved["first_rate"],x),(sum(v.values()),saved["second_rate"],y)]:
                assert rate==actual/n and isclose(coord/(1-z),rate,abs_tol=1e-12)
    print(f"Verified {len(retained)} salt-identical pairs, {len(repeats)} identical repeats and all paired reports.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("summary", type=Path)
    args = parser.parse_args()
    verify(args.workbook,json.loads(args.summary.read_text()))

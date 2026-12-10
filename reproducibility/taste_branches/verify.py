"""Independently verify the two branches from workbook cells and exact subset counts."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
from math import comb, isclose, prod
from pathlib import Path

from openpyxl import load_workbook

DIGEST = "446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3"
CHANNELS = ("Salty", "Sweet", "Acid", "Lemon", "Basil")
LATE = ("S02", "S08", "S11", "S14")


def exact_dist(n, sizes):
    """Choose a uniform subset per recipe; track people seen zero or one time."""
    states = {(n, 0): 1}
    for size in sizes:
        next_states = Counter()
        for (zero, once), weight in states.items():
            many = n-zero-once
            for new in range(min(zero, size)+1):
                for second in range(min(once, size-new)+1):
                    again = size-new-second
                    if again <= many:
                        ways = comb(zero, new)*comb(once, second)*comb(many, again)
                        next_states[zero-new, once+new-second] += weight*ways
        states = next_states
    counts = Counter()
    for (zero, once), weight in states.items():
        counts[n-zero-once] += weight
    assert sum(counts.values()) == prod(comb(n, k) for k in sizes)
    return counts


def verify(path, result):
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    book = load_workbook(path, data_only=True, read_only=True)
    names = [f"S{i:02d}" for i in range(1, 15)]
    trials = names + [s+"_2" for s in LATE]
    traces = defaultdict(dict)
    for name, time, channel, quantity in list(book["Stimuli"].values)[1:]:
        if name in trials and channel in CHANNELS:
            assert (time, channel) not in traces[name]
            traces[name][time, channel] = quantity
    keys = {(t, c) for t in range(1, 31) for c in CHANNELS}
    assert all(set(traces[s]) == keys for s in trials)
    assert all(traces[s] == traces[s+"_2"] for s in LATE)
    m = result["matching"]
    gates = [[], [], [], []]
    lengths = Counter()
    longest_data = []
    for u,v in combinations(names, 2):
        a,b = traces[u],traces[v]
        differences = sorted((t,c) for t,c in keys if a[t,c] != b[t,c])
        if not any(t > 6 and c == "Salty" for t,c in differences):
            continue
        first = differences[0][0]
        lengths[first-1] += 1
        longest_data.append((first-1,[u,v], [c for c in CHANNELS if (first,c) in differences]))
        pure = all(c == "Salty" for _,c in differences)
        salts = [[trace[t,"Salty"] for t in range(1,31)] for trace in [a,b]]
        equal = (sum(salts[0]),max(salts[0])) == (sum(salts[1]),max(salts[1]))
        for k, holds in enumerate([first>4, first>6, first>6 and pure, first>6 and pure and equal]):
            if holds:
                gates[k].append([u,v])
    assert [len(x) for x in gates] == m["checks"] and gates == m["eligible_pairs"]
    assert comb(len(names),2) == m["total_pairs"] and sum(lengths.values()) == m["different_later_salt"]
    assert dict(sorted(lengths.items())) == {int(k):v for k,v in m["exact_prefix_histogram"].items()}
    assert max(lengths) == m["longest_common_prefix_seconds"]
    assert [dict(pair=pair,first_different_second=p+1,different_channels=c) for p,pair,c in longest_data
            if p == max(lengths)] == m["longest_matches"]

    responses = defaultdict(dict)
    for row in list(book["AEF-RATA"].values)[1:]:
        _,participant,recipe,period,attr,score = row[:6]
        if period == "A" and attr == "Salty" and recipe in trials:
            assert recipe not in responses[participant] and score in (None,0,1,2,3)
            responses[participant][recipe] = bool(score)
    assert all(set(v)==set(trials) for v in responses.values())
    r = result["reporters"]
    pos = Counter()
    recipes = Counter()
    joint = [[0,0],[0,0]]
    sizes = Counter()
    overlap = no_salt_total = 0
    for v in responses.values():
        by_recipe = {s:v[s]+v[s+"_2"] for s in LATE}
        hits = sum(by_recipe.values())
        count = sum(x>0 for x in by_recipe.values())
        pos[hits] += 1
        recipes[count] += 1
        sizes.update(s for s,x in by_recipe.items() if x>0)
        no_salt = v["S04"]+v["S05"]
        no_salt_total += no_salt
        joint[int(bool(hits))][int(bool(no_salt))] += 1
        if no_salt:
            overlap += hits
    n = len(responses)
    total = sum(k*v for k,v in pos.items())
    multiple = sum(v for k,v in recipes.items() if k>=2)
    assert n == r["people"] and total == r["late_salt_selections"] and 8*n == r["late_salt_trials"]
    assert n-pos[0] == r["people_any"] and multiple == r["people_multiple_recipes"]
    assert [pos[k] for k in range(9)] == r["people_by_positive_trials"]
    assert [recipes[k] for k in range(5)] == r["people_by_distinct_positive_recipes"]
    assert dict(sizes) == r["positive_people_by_recipe"]
    assert no_salt_total == r["no_added_salt_selections"] and 2*n == r["no_added_salt_trials"]
    assert joint == r["cross_rows_late_no_yes_cols_background_no_yes"]
    assert overlap == r["late_salt_selections_from_overlap"]
    numerators = [total-max(pos),total-min(pos)]
    assert numerators == r["leave_one_out_positive_count_range"]
    assert [v/(8*(n-1)) for v in numerators] == r["leave_one_out_rate_range"]
    for a,b,coords in [(len(gates[0])/m["total_pairs"],len(gates[1])/m["total_pairs"],m["sphere_4s_6s"]),
                        ((n-pos[0])/n,multiple/n,r["sphere_any_multiple"])]:
        x,y,z = coords
        assert isclose(x*x+y*y+z*z,1) and isclose(x/(1-z),a) and isclose(y/(1-z),b)
    exact = exact_dist(n, [sizes[s] for s in LATE])
    weight = sum(exact.values())
    mean = sum(k*v for k,v in exact.items())/weight
    tail = sum(v for k,v in exact.items() if k>=multiple)/weight
    assert isclose(mean,r["shuffle"]["expected_people"])
    assert abs(tail-r["shuffle"]["plus_one_upper_tail"]) < 0.015
    return dict(exact_expected_recurrent_people=mean,exact_upper_tail=tail,
                distinct_program_pairs=m["total_pairs"],people=n)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("summary", type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(args.workbook, json.loads(args.summary.read_text())), indent=2))

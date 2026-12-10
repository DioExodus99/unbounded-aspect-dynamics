"""Compare within-person reports when the 30-second salt program is identical."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "taste_repeats"))
from analyze import sphere
from data import ATTR, PROGRAMS, RECIPES, programs, workbook


def paired_table(first, second):
    n = len(first)
    assert n and first.index.equals(second.index)
    counts = np.bincount(first.to_numpy(int)*2 + second.to_numpy(int), minlength=4)
    neither, second_only, first_only, both = map(int, counts)
    first_rate, second_rate = ((first_only+both)/n, (second_only+both)/n)
    different = first_only + second_only
    interval = binomtest(different, n).proportion_ci(confidence_level=.95, method="exact")
    return dict(n=n, neither=neither, first_only=first_only, second_only=second_only, both=both,
                first_rate=first_rate, second_rate=second_rate,
                signed_difference=(second_only-first_only)/n, discordant=different,
                discordance_rate=different/n, discordance_95=[interval.low, interval.high],
                sphere_first_second=sphere(first_rate, second_rate))


def analyze(sheets):
    course = programs(sheets["Stimuli"])
    rows = sheets["AEF-RATA"].dropna(subset=["Consumer"])
    assert len(rows) == 49*18*8*3 and set(rows.Stimulus) == set(PROGRAMS)
    assert set(rows.Period) == {"A","E","F"} and set(rows.Attribute) == set(ATTR)
    assert not rows.duplicated(["Consumer","Stimulus","Period","Attribute"]).any()
    raw = rows[rows.Attribute.eq("Salty")].pivot(index="Consumer", columns=["Stimulus","Period"], values="Score")
    assert raw.shape == (49, 18*3) and np.isin(raw.fillna(0), [0,1,2,3]).all()
    selection = raw.fillna(0).gt(0)
    def compare(a,b):
        return {label:paired_table(selection[(a,period)], selection[(b,period)])
                for label,period in (("beginning","A"),("finish","F"))}

    pairs = list(combinations(PROGRAMS[:14], 2))
    kept, primary_recipes = [], set()
    for a,b in pairs:
        diffs = course[a] != course[b]
        if diffs[:,0].any():
            continue
        changed_times = np.flatnonzero(diffs.any(axis=1))
        prefix = int(changed_times[0]) if len(changed_times) else len(diffs)
        primary = prefix >= 7 and len(changed_times) > 0
        if primary:
            primary_recipes.update((a,b))
        kept.append(dict(pair=[a,b],start_match_seconds=prefix,
                         first_different_second=prefix+1 if len(changed_times) else None,
                         other_channels_differing=[ATTR[i] for i in np.flatnonzero(diffs.any(axis=0))],
                         primary=bool(primary),reports=compare(a,b)))
    repeats = [dict(pair=[a,a+"_2"],reports=compare(a,a+"_2"))
               for a in sorted(primary_recipes.intersection(RECIPES))]
    return dict(total_distinct_pairs=len(pairs), retained_pairs=kept, identical_recipe_repeats=repeats)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, help="Original data.xlsx, or omit to download and verify")
    args = parser.parse_args()
    print(json.dumps(analyze(workbook(args.workbook)), indent=2, allow_nan=False))

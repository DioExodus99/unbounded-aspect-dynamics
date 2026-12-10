"""Independently check source data, 5,000 published rows and full-refit primary intervals."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from itertools import permutations
from pathlib import Path
import sys

import numpy as np
import openpyxl
from scipy.stats import t

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "taste_repeats"))
from data import ATTR, RULES, RECIPES, SHA256
from verify import from_sheet

PER = ("beginning", "middle", "finish", "any period")


def fit_losses(x, z, y, fold, duplicate):
    # Direct training-cell masks implement a separate version of the scoring formula.
    out = np.empty((len(y), 4))
    for k in range(4):
        train = fold != k
        marginal = (sum(y[train])+1)/(sum(train)+2)
        for cue in (0,1):
            cue_train = train & (x == cue)
            cue_p = (sum(y[cue_train])+4*marginal)/(sum(cue_train)+4)
            for own in (0,1):
                target_train = train & (z == own)
                target_p = (sum(y[target_train])+4*marginal)/(sum(target_train)+4)
                j = target_train & (x == cue)
                full_p = target_p if duplicate else (sum(y[j])+4*target_p)/(sum(j)+4)
                test = (~train) & (x == cue) & (z == own)
                out[test] = (y[test, None] - [marginal,cue_p,target_p,full_p])**2
    return out


def independent(workbook, results):
    assert hashlib.sha256(workbook.read_bytes()).hexdigest() == SHA256
    book = openpyxl.load_workbook(workbook, read_only=True, data_only=True)
    tabs, groups, _ = from_sheet(book)
    course = {}
    for name, sec, attr, val in list(book["Stimuli"].values)[1:]:
        if attr in ATTR[:5]:
            course.setdefault(name,{})[sec, attr] = val
    for s in RECIPES:
        assert len(course[s]) == 150 and course[s] == course[s+"_2"]
    book.close()
    def vec(rule, recipe, descriptor, period):
        a = tabs[rule, recipe, ATTR.index(descriptor)]
        return a.max(axis=1) if period == "any period" else a[:,PER.index(period)]
    def inputs(r):
        rule = RULES.index(r["rule"])
        recipe = r["recipe"]
        a, b = r["source_period"], r["repeat_period"]
        x = vec(rule, recipe, r["cue"], a)
        z = vec(rule, recipe, r["target"], a)
        y = vec(rule, recipe+"_2", r["target"], b)
        return x, z, y, np.asarray(groups[max(0,rule-2)])
    records = []
    for path in sorted(results.glob("phases_*.tsv")):
        with path.open() as f:
            records.extend(csv.DictReader(f, delimiter="\t"))
    assert [int(r["phase"]) for r in records] == list(range(50201,55201))
    assert len({r["question"] for r in records}) == 5000
    key_fields = ("recipe","rule","cue","target","source_period","repeat_period")
    assert len({tuple(r[f] for f in key_fields) for r in records}) == 5000
    summary = json.loads((results/"summary.json").read_text())
    statuses = Counter()
    for r in records:
        x,z,y,fold = inputs(r)
        assert len(y) == int(r["people"])
        loss = fit_losses(x,z,y,fold,r["cue"]==r["target"])
        means = loss.mean(axis=0)
        gains = loss[:,2] - loss[:,3]
        counts = [sum((x==a)&(y==b)) for a,b in ((0,0),(0,1),(1,0),(1,1))]
        assert counts == [int(r[k]) for k in ("neither","target_only","cue_only","both")]
        outer = np.outer(x,y)
        off = ~np.eye(len(y),dtype=bool)
        observed = [*means, means[0]-means[1], gains.mean(), np.diag(outer).mean()-outer[off].mean(),
                    *(gains[fold==k].mean() for k in range(4))]
        keys = ["marginal_loss","cue_loss","own_target_loss","augmented_loss","cue_gain","added_gain",
                "same_person_joint_excess",*(f"fold_{k}_gain" for k in range(1,5))]
        np.testing.assert_allclose(observed,[float(r[k]) for k in keys],atol=2e-12,rtol=0)
        sx,sy,sz = (float(r[k]) for k in ("sphere_x","sphere_y","sphere_z"))
        np.testing.assert_allclose([sx/(1-sz),sy/(1-sz),sx*sx+sy*sy+sz*sz],
                                   [x.mean(),y.mean(),1],atol=2e-12,rtol=0)
        back = records[int(r["reverse_phase"])-50201]
        assert (back["recipe"],back["rule"],back["cue"],back["target"],back["source_period"],back["repeat_period"]) == (
            r["recipe"],r["rule"],r["target"],r["cue"],r["repeat_period"],r["source_period"])
        assert back["reverse_phase"] == r["phase"] and back["added_gain"] == r["reverse_added_gain"]
        sign = "tie" if abs(gains.mean())<=1e-12 else "forecast improved" if gains.mean()>0 else "forecast worsened"
        assert sign == r["conclusion"]
        if r["cue"]!=r["target"]:
            statuses[sign]+=1
    assert statuses == summary["cross_descriptor"]
    words = "can sweetness predict saltiness".split()
    assert set((results/"word_orders.txt").read_text().splitlines()) == {" ".join(p) for p in permutations(words)}
    # Independently locate both predefined directions and refit every person deletion.
    def primary(cue, src, target, dst):
        return [r for r in records if (r["rule"],r["cue"],r["source_period"],r["target"],r["repeat_period"]) ==
                (RULES[0],cue,src,target,dst)]
    directions = [primary("Sweet","finish","Salty","beginning"), primary("Salty","beginning","Sweet","finish")]
    estimates = []
    for omit in range(-1,49):
        values = []
        for subset in directions:
            assert len(subset)==4
            recipe_loss=[]
            for r in subset:
                x,z,y,f = inputs(r)
                keep = np.arange(len(y)) != omit
                l = fit_losses(x[keep],z[keep],y[keep],f[keep],False)
                recipe_loss.append(l[:,2]-l[:,3])
            values.append(np.mean(recipe_loss))
        estimates.append([*values,values[0]-values[1]])
    est = np.array(estimates)
    radius = t.ppf(.975,48)*48/np.sqrt(49)*np.std(est[1:],axis=0,ddof=1)
    for idx, key in enumerate(("sweet_finish_to_salty_beginning","salty_beginning_to_sweet_finish","forward_minus_reverse")):
        out = summary["primary"][key]
        np.testing.assert_allclose([out["gain"],*out["interval"]],[est[0,idx],est[0,idx]-radius[idx],est[0,idx]+radius[idx]],atol=1e-12)
    print("Verified 5,000 phases, 20,000 checks, 5,000 sphere inverses, both primary directions and their paired interval.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("workbook",type=Path)
    ap.add_argument("results",type=Path)
    args=ap.parse_args()
    independent(args.workbook,args.results)

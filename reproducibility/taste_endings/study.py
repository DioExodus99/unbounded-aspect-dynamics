"""UAD 90205–95204. One public workbook, aggregate outputs, no participant rows."""
from pathlib import Path
from itertools import product, combinations
import argparse
import csv
import json
import math
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reproducibility/taste_repeats"))
from data import ATTR, PROGRAMS, RULES, workbook, programs, profiles

FIRST = 90205
PRIMARY = ("S12", "S13", "Salty", "finish")
SIGNS = {
    "Opposite": (0, 1, 0, -1, 1, 0, -1, 0),
    "Level": (0, 1, 0, -1, 1, -1, 0, 0),
    "Together": (0, 1, 0, -1, 0, -1, 1, 0),
    "Same start": (0, 0, 0, -1, 1, -1, 1, 0),
}
ARCHIVE_Q = [
    ("How does the panel shift at the beginning compare with its shift {later} for {case}?", "mean X", "mean Y"),
    ("Which pattern is more common for {case}, a reversal or the same nonzero direction from the start to the {period}?", "opposite", "same"),
    ("Where does a one-period difference appear more often for {case}, at the start or {later}?", "start only", "later only"),
    ("Does matching each person’s start and {period} change the average sign product versus pairing different people for {case}?", "paired product", "cross-person product"),
    ("Can the {period} direction improve prediction of a held-out person’s starting direction for {case}?", "baseline error", "conditional error"),
]
DESIGN_Q = [
    ("How much of the programmed start difference appears in the scoring window for {case}?", "early area", "target area"),
    ("Beyond the last two inputs, what does prior flow contribute to the finish for {case}?", "finish area", "last inputs alone"),
    ("Could choosing by a weaker finish imitate choosing by a stronger start for {case}?", "early rule", "inverse finish"),
    ("Would choosing the weaker combined middle and finish imitate the stronger start for {case}?", "early rule", "inverse remainder"),
    ("When the clock is aligned, how does the start-based choice probability compare with that for {case}?", "shifted clock", "aligned clock"),
]


def brier(table):
    """LOO with each occupied cell weighted by the number of test people in it."""
    n = table.sum()
    levels = np.eye(3)
    baseline = (table.sum(axis=1)[None, :] - levels + 1) / (n - 1 + 3)
    conditional = (table.T[None, :, :] - levels[:, None, :] + 4*baseline[:, None, :])
    conditional = conditional / (table.sum(axis=0)[None, :, None] - 1 + 4)
    base_err = ((baseline - levels)**2).sum(axis=1)
    cond_err = ((conditional - levels[:, None, :])**2).sum(axis=2)
    return ((table.sum(axis=1) @ base_err)/n, (table * cond_err).sum()/n)


def measures(t):
    n = t.sum()
    signs = np.array([-1, 0, 1])
    sx, sy = signs @ t.sum(axis=1), t.sum(axis=0) @ signs
    prod = signs @ t @ signs
    return np.array([
        [sx/n, sy/n],
        [(t[0, 2]+t[2, 0])/n, (t[0, 0]+t[2, 2])/n],
        [(t[0, 1]+t[2, 1])/n, (t[1, 0]+t[1, 2])/n],
        [prod/n, (sx*sy-prod)/(n*(n-1))],
        brier(t),
    ])


def interval(k, n):
    z = 1.959963984540054
    p = k/n
    m = (p+z*z/(2*n))/(1+z*z/n)
    r = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return [m-r, m+r]


def eligible(traces):
    for a, b in combinations(PROGRAMS[:14], 2):
        same = traces[a].sum(axis=0) == traces[b].sum(axis=0)
        moved = (traces[a] != traces[b]).any(axis=0)
        if (same & moved).any():
            yield a, b


def empirical(book, rows, catalog):
    sheets = workbook(book)
    p = programs(sheets["Stimuli"])
    panels, _ = profiles(sheets)
    pairs = list(eligible(p))
    assert len(pairs) == 10
    for (a, b), (rule, (_, arr)), (j, label), (k, period) in product(
            pairs, zip(RULES, panels), enumerate(ATTR[:5]), [(1, "middle"), (2, "finish")]):
        before = arr[:, PROGRAMS.index(a), j][:, [0, k]]
        after = arr[:, PROGRAMS.index(b), j][:, [0, k]]
        diff = after - before
        valid = np.isfinite(diff).all(axis=1)
        x, y = diff[valid].astype(int).T
        t = np.zeros((3, 3), dtype=int)
        np.add.at(t, (x+1, y+1), 1)
        n = len(x)
        assert n >= 4 and t.sum() == n
        values = measures(t)
        # Deleting one person in the same cell gives the same reduced table.
        sensitivity = []
        for cell in zip(*np.nonzero(t)):
            sub = t.copy()
            sub[cell] -= 1
            v = measures(sub)
            sensitivity.append(v[:, 0] - v[:, 1])
        start = FIRST + len(rows)
        case = f"{a} vs {b}, {label.lower()}, {rule}"
        opposites = int((x*y == -1).sum())
        item = dict(source="reports", pair=[a,b], label=label, rule=rule, period=period,
                    n=n, excluded=int((~valid).sum()), table=t.tolist(), opposite=opposites,
                    opposite_wilson95=interval(opposites, n), varied_X=len(set(x))>1,
                    varied_Y=len(set(y))>1, start_nonzero=int((x!=0).sum()),
                    program_totals={s:p[s][:, j].reshape(3,10).sum(axis=1).tolist() for s in (a,b)})
        catalog[start] = item
        for idx, (q,left,right) in enumerate(ARCHIVE_Q):
            question = q.format(period=period, later="at the finish" if k==2 else "in the middle", case=case)
            lo, hi = np.min(sensitivity, axis=0)[idx], np.max(sensitivity, axis=0)[idx]
            add(rows, start, idx, question, left, right, values[idx], lo, hi, item)
    assert len(rows) == 2500


def logistic(d):
    return 1/(1+math.exp(-d/0.2))


def simulate(sign, a, r, shift):
    raw = np.array(sign, dtype=float)*2*a
    # Propagate the complete trace and the part due to bins 7 and 8 separately.
    inputs = np.column_stack([raw, np.r_[np.zeros(6), raw[6:]]])
    out = np.zeros((9, 2))
    for t in range(9):
        out[t] = r*out[t-1] + (1-r)*(inputs[t] if t < 8 else 0)
    time = np.arange(9)
    cuts = np.array([0., 2., 6., 8.]) + shift
    def integrate(cut):
        return np.clip(cut[:, None]-time, 0, 1) @ out
    (e,m,f), (_,_,contrib) = np.diff(integrate(cuts), axis=0).T
    aligned = out[:2, 0].sum()
    # Outside the window: unused part of bins 1–9 plus analytic infinite tail.
    remainder = out[:, 0].sum() - (e+m+f) + out[-1, 0]*r/(1-r)
    assert abs(e+m+f+remainder) < 1e-12
    values = np.array([[e,raw[:2].sum()], [f,contrib], [logistic(e),logistic(-f)],
                       [logistic(e),logistic(-m-f)], [logistic(e),logistic(aligned)]])
    return values, [float(x) for x in (e,m,f,remainder)]


def designs(rows, catalog):
    for (name, sign), ai, ri, si in product(SIGNS.items(), range(1,6), range(5), range(-2,3)):
        assert sorted(sign) == [-1,-1,0,0,0,0,1,1]
        a, r, shift = ai/10, ri/5, si/4
        main, areas = simulate(sign,a,r,shift)
        before = simulate(sign,a,r,shift-.25)[0]
        after = simulate(sign,a,r,shift+.25)[0]
        start = FIRST+len(rows)
        item = dict(source="model",program=name,amplitude=a,persistence=r,offset=shift,
                    areas=areas,signs=list(sign))
        catalog[start] = item
        case = f"{name}, amplitude {a:.1f}, persistence {r:.1f}, offset {shift:+.2f} bins"
        for idx, (q,left,right) in enumerate(DESIGN_Q):
            add(rows,start,idx,q.format(case=case),left,right,main[idx],
                before[idx,0]-before[idx,1],after[idx,0]-after[idx,1],item)


def clean(v):
    return 0. if abs(v) < 1e-13 else float(v)


def add(rows, start, idx, question, left, right, values, third, fourth, item):
    is_data = item["source"] == "reports"
    parent = ([None,0,0,1,3] if is_data else [None,0,1,2,0])[idx]
    a,b = map(float, values)
    d = 1+a*a+b*b
    x,y,z = 2*a/d,2*b/d,(d-2)/d
    err = max(abs(x/(1-z)-a),abs(y/(1-z)-b),abs(x*x+y*y+z*z-1))
    assert err < 1e-12 and np.sign(clean(a-b)) == np.sign(clean(x-y))
    unit = (["signed selection","fraction","fraction","sign product","Brier loss"] if is_data
            else ["area","area","probability","probability","probability"])[idx]
    ans = "tie" if clean(a-b)==0 else ("left larger" if a>b else "right larger")
    rows.append(dict(phase=start+idx,root=start,source=item["source"],
                     parent=(start+parent if parent is not None else ("60205–65204" if is_data else "46195")),
                     question=question,unit=unit,left=left,right=right,A=clean(a),B=clean(b),
                     delta=clean(a-b),check3=clean(third),check4=clean(fourth),comparison=ans,
                     sphere_x=x,sphere_y=y,sphere_z=z,max_error=err))


def write(out, rows, catalog):
    pages = out/"phases"
    data = out/"results/taste_branches/endings"
    pages.mkdir(parents=True,exist_ok=True)
    data.mkdir(parents=True,exist_ok=True)
    assert len(catalog)==1000 and len(rows)==len(set(x["question"] for x in rows))==5000
    assert [x["phase"] for x in rows]==list(range(FIRST,FIRST+5000))
    assert all(len({x["question"].split()[0] for x in rows[i:i+5]})==5 for i in range(0,5000,5))
    (data/"cases.json").write_text(json.dumps(catalog,ensure_ascii=False,indent=1)+"\n")
    for i in range(0,5000,250):
        block = rows[i:i+250]
        start = block[0]["phase"]
        end = start+249
        stem = f"{start:06}-{end:06}"
        with (data/(stem+".tsv")).open("w") as f:
            w = csv.DictWriter(f,fieldnames=block[0].keys(),delimiter="\t",lineterminator="\n")
            w.writeheader()
            w.writerows(block)
        back = (f"[Previous]({start-250:06}-{end-250:06}.md) · [Directory](README.md)")
        if i<4750:
            back += f" · [Next]({start+250:06}-{end+250:06}.md)"
        base = "../results/taste_branches/endings/"
        detail = ("Paired observations. Checks 3 and 4 give the lowest and highest A − B after deleting one person."
                  if i<2500 else "Illustrative model. Checks 3 and 4 give A − B at clock offsets a quarter bin earlier and later.")
        lines = [f"# Phases {start:,}–{end:,}","",back,"",
                 f"[Study and units]({base}README.md) · [All four checks and sphere coordinates]({base}{stem}.tsv) · [Question branches](../reproducibility/taste_endings/README.md)",
                 "",detail,"","| Phase | Question | A | B | A − B |","|---:|---|---:|---:|---:|"]
        for row in block:
            lines.append("| {phase} | {question} | {left} {A:.5f} | {right} {B:.5f} | {delta:+.5f} |".format(**row))
        (pages/(stem+".md")).write_text("\n".join(lines)+"\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("workbook")
    ap.add_argument("output",type=Path)
    args = ap.parse_args()
    rows, catalog = [], {}
    empirical(args.workbook, rows, catalog)
    designs(rows, catalog)
    write(args.output, rows, catalog)
    print("Wrote",len(rows),"questions. Maximum sphere residual",max(x["max_error"] for x in rows))
    for key,case in catalog.items():
        if case["source"]=="reports" and (*case["pair"],case["label"],case["period"])==PRIMARY:
            print(key,case["rule"],case["table"],case["opposite_wilson95"],
                  [round(x["delta"],5) for x in rows[key-FIRST:key-FIRST+5]])

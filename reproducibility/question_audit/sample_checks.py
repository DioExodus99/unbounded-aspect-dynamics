"""Small-sample readouts. Use original selections and never estimate an empty cell."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reproducibility/question_tree"))
import evaluate as tree
from score import Split, rate, smooth, total, loss_sum
from series_plan import OPS


@lru_cache(maxsize=1)
def panels():
    return tree.samples()


@lru_cache(maxsize=128)
def grouped(domain, target, split):
    groups = defaultdict(lambda: [0]*4)
    data = panels()[domain, target, split]
    other = panels()[domain, 1-target, split]
    for bits, y, z in zip(data.x, data.y, other.y, strict=True):
        counts = groups["".join(map(str, bits))]
        for i, number in enumerate((1, y, z, y*z)):
            counts[i] += int(number)
    return groups


def decision(checks):
    if any(x is not None and not x for x in checks):
        return "criterion not met"
    if all(x is not None for x in checks):
        return "criterion met"
    return "unknown"


def detail(checks):
    return ", ".join("undefined" if x is None else "pass" if x else "fail" for x in checks)


def on_rows(row, original):
    d, y, a = row["domain"], int(row["target"]), int(row["a"])
    if row.get("kind") == "resolve":
        s = panels()[d, y, "eval"]
        groups = defaultdict(lambda: [[], []])
        for x, outcome in zip(s.x, s.y):
            groups[tuple(np.delete(x, a))][x[a]].append(outcome)
        mixed = [pair for pair in groups.values() if all(pair) and len(set(pair[0]+pair[1])) == 2]
        if not mixed:
            return "unknown", "No mixed parent with observations on both sides."
        found = any(len(set(left)) == len(set(right)) == 1 and left[0] != right[0] for left,right in mixed)
        return decision([found]), f"With at least one observation per side, {len(mixed)} mixed parents were eligible."
    if "species" in row or row.get("kind") or row.get("method") == "overlap":
        raise ValueError("Unexpected question family")
    b = int(row["b"])
    if "method" in row:
        c, e = (Split(grouped(d, y, s), a, b, row["rule"]) for s in ("cal", "eval"))
        checks = series_checks(row["method"], c, e)
    else:
        assert row["tree"] != "23473", "This external transfer has different models"
        c, e = (panels()[d, y, s] for s in ("cal", "eval"))
        checks = tree_checks(row, c, e, a, b)
    assert len(original) == len(checks) == 4
    for i, check in enumerate(original):
        status = check.get("status", check.get("result"))
        if status != "insufficient":
            checks[i] = status == "pass"
    return decision(checks), "Original supported checks and small-sample readings, in original order: " + detail(checks)


def series_checks(method, c, e):
    if method == "enrichment":
        def diff(g0, g1):
            return rate(g1)-rate(g0) if g0[0] and g1[0] else None
        raw = [diff(*s.gate) for s in (c,e)]
        weighted = []
        for cells in e.strata.values():
            g0, g1 = [total(x for i,x in enumerate(cells) if e.rule[i]==bit) for bit in (0,1)]
            delta = diff(g0, g1)
            if delta is not None:
                weighted.append((min(g0[0], g1[0]), delta, g0[0]+g1[0]))
        covered = sum(n for _,_,n in weighted)
        matched = sum(w*d for w,d,_ in weighted)/sum(w for w,_,_ in weighted) if weighted and covered*2>=e.all[0] else None
        deviations = []
        if min(g[0] for g in e.gate) >= 2:
            for level, g in enumerate(e.gate):
                for bit, count in ((0, g[0]-g[1]), (1, g[1])):
                    if count:
                        rates = list(map(rate, e.gate))
                        rates[level] = Fraction(g[1]-bit, g[0]-1)
                        deviations.append(rates[1]-rates[0])
        return [v > 0 if v is not None else None for v in [*raw, matched, min(deviations, default=None)]]
    if method == "compression":
        def compare(s, flip=False, match=False):
            diffs, seen, covered = [], set(), 0
            for cells in s.strata.values() if match else [s.pattern]:
                used = set()
                for i, j in s.pairs:
                    p,q = cells[i],cells[j]
                    if min(p[0],q[0]) == 0:
                        continue
                    used.update((i,j))
                    seen.add((i,j))
                    diffs.append(abs(rate(p)-rate(q)))
                    if flip:
                        for left,right in ((p,q),(q,p)):
                            diffs.extend(abs(Fraction(h,left[0])-rate(right)) for h in (left[1]-1,left[1]+1) if 0<=h<=left[0])
                covered += sum(cells[i][0] for i in used)
            if any(x > Fraction(1,10) for x in diffs):
                return False
            if seen != set(s.pairs) or (match and 2*covered < s.all[0]):
                return None
            return True
        return [compare(c), compare(e), compare(e, match=True), compare(e, flip=True)]
    if method == "sphere":
        checks = []
        for src, dest in ((c,e),(e,c)):
            if min(x[0] for s in (src,dest) for x in s.gate) == 0:
                checks.extend([None,None])
                continue
            ref = smooth(src.all)
            p = [smooth(g) for g in src.gate]
            predictions = [[float(tree.pooled(v, ref, sphere)) for v in p] for sphere in (False,True)]
            for log in (False,True):
                left,right = [sum(loss_sum(g,v,log) for g,v in zip(dest.gate,probs))/dest.all[0] for probs in predictions]
                checks.append(left-right>1e-12)
        return checks
    assert method == "erasure"
    if min(g[0] for g in c.gate)==0 or not e.all[0]:
        return [None]*4
    p = [smooth(c.gate[c.rule[i]]) for i in range(4)]
    base = loss_sum(e.all, smooth(c.all))/e.all[0]
    patterns = [p]
    for bit in (1,2):
        keep = []
        for i in range(4):
            idx = [j for j in range(4) if (i & bit)==(j & bit)]
            n = sum(c.pattern[j][0] for j in idx)
            keep.append(sum(p[j]*c.pattern[j][0] for j in idx)/n if n else None)
        patterns.append(keep)
    scores = []
    for preds in patterns:
        loss = sum(loss_sum(g,v) for g,v in zip(e.pattern,preds) if g[0] and v is not None)
        scores.append(None if any(g[0] and v is None for g,v in zip(e.pattern,preds)) else base-loss/e.all[0]>1e-12)
    if None in scores[1:]:
        scores.append(None)
    else:
        adverse = sum(g[1]*(1-min(u,v))**2+(g[0]-g[1])*max(u,v)**2 for g,u,v in zip(e.pattern,*patterns[1:]) if g[0])
        scores.append(base-adverse/e.all[0]>1e-12)
    return scores


def tree_checks(row, c, e, a, b):
    op = np.array(OPS[row["rule"]])
    gc,ge = [op[2*s.x[:,a]+s.x[:,b]] for s in (c,e)]
    third = int(row["third"])
    def gain(y,u,v,floor,metric="brier"):
        if not len(y) or min(floor)<1:
            return None
        def loss(p):
            if metric=="log":
                return -np.mean(np.where(y,np.log(p),np.log1p(-p)))
            if metric=="angle":
                return np.mean((np.arcsin(np.sqrt(p))-y*np.pi/2)**2)
            return np.mean((y-p)**2)
        return loss(u)-loss(v)>1e-12
    slot = row["slot"]
    if slot=="root":
        bc,bc_n = tree.crossfit(c,gc)
        pc,pc_n = tree.crossfit(c,2*gc+c.x[:,third])
        be,be_n = tree.forecasts(c.y,gc,ge)
        pe,pe_n = tree.forecasts(c.y,2*gc+c.x[:,third],2*ge+e.x[:,third])
        floor = np.minimum(be_n,pe_n)
        blocks = []
        for k in range(4):
            mask = e.fold==k
            blocks.append(gain(e.y[mask],be[mask],pe[mask],floor[mask]))
        # One failing block suffices even when a different block is absent.
        worst = False if False in blocks else None if None in blocks else True
        return [gain(c.y,bc,pc,np.minimum(bc_n,pc_n)), gain(e.y,be,pe,floor), gain(e.y,be,pe,floor,"angle"), worst]
    side = int(slot.startswith("present"))
    c,e = c.subset(gc==side), e.subset(ge==side)
    if slot.endswith("followup"):
        fourth = int(row["fourth"])
        def code(s):
            return 2*s.x[:,third]+s.x[:,fourth] if row["route"]=="add" else s.x[:,fourth]
        base,bn = tree.forecasts(c.y,c.x[:,third],e.x[:,third])
        pred,pn = tree.forecasts(c.y,code(c),code(e))
        ref = (sum(c.y)+.5)/(len(c.y)+1)
        return [gain(e.y,tree.pooled(base,ref,mode),tree.pooled(pred,ref,mode),np.minimum(bn,pn),metric) for mode in (False,True) for metric in ("brier","log")]
    others = [i for i in range(5) if i not in (a,b,third)]
    cn,ch = tree.counts(c.y,c.x[:,third])
    if min(cn[:2])==0:
        return [None]*4
    en,eh = tree.counts(e.y,e.x[:,third])
    direction = 1 if ch[1]*cn[0] >= ch[0]*cn[1] else -1
    def contrast(n,h):
        return direction*(Fraction(int(h[1]),int(n[1]))-Fraction(int(h[0]),int(n[0])))
    def enough(v):
        return v >= Fraction(1,10) if v is not None else None
    def raw(n,h):
        return contrast(n,h) if min(n[:2])>0 else None
    ix = 2*e.x[:,others[0]]+e.x[:,others[1]]
    covered, weight, weighted = 0,0,Fraction(0)
    for i in np.unique(ix):
        mask = ix==i
        n,h = tree.counts(e.y[mask],e.x[mask,third])
        w = int(min(n[:2]))
        if w:
            weight += w
            covered += int(sum(n))
            weighted += w*contrast(n,h)
    match = weighted/weight if weight and 2*covered>=len(e.y) else None
    flips = []
    if min(en[:2])>0:
        for level in (0,1):
            for change in (-1,1):
                h = eh.copy()
                h[level] += change
                if 0<=h[level]<=en[level]:
                    flips.append(contrast(en,h))
    return [enough(v) for v in (raw(cn,ch),raw(en,eh),match,min(flips,default=None))]

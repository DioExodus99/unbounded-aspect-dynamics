"""Score one fixed question against a calibration/evaluation panel."""
from collections import defaultdict
from fractions import Fraction
from math import asin, sin, sqrt


def sign(value):
    if value > 0:
        return "yes"
    return "no" if value < 0 else "tie"


def tally(rows, columns, target):
    groups = defaultdict(lambda: [0, 0])
    for _, _, x, y in rows:
        pair = groups[tuple(x[i] for i in columns)]
        pair[0] += y[target]
        pair[1] += 1
    return groups


def fmt(value):
    return "" if value is None else format(float(value), ".14g")


def score(test, rows):
    kind, a, b, y = (test[k] for k in ("kind", "a", "b", "target"))
    ev = [r for r in rows if r[1] == "eval"]
    out = dict(decision="", metric="", value="", support="", witness="", evidence="")
    def finish(decision, metric, value, support, evidence, witness=""):
        out.update(decision=decision, metric=metric, value=fmt(value), support=support,
                   evidence=evidence, witness=witness)
        return out

    if kind in ("necessary", "sufficient"):
        if kind == "necessary":
            applicable = [r for r in ev if r[3][y]]
            exceptions = [r for r in applicable if not r[2][a]]
        else:
            applicable = [r for r in ev if r[2][a]]
            exceptions = [r for r in applicable if not r[3][y]]
        candidates = exceptions or applicable
        witness = candidates[0][0] if candidates else ""
        decision = "no" if exceptions else ("yes" if len(applicable) >= 5 else "insufficient")
        return finish(decision, "exceptions", len(exceptions), len(applicable),
                      f"{len(exceptions)} exceptions among {len(applicable)} applicable cases.", witness)

    if kind == "geometry":
        cal = [r for r in rows if r[1] == "cal"]
        hits = sum(r[3][y] for r in cal)
        baseline = (hits + .5) / (len(cal) + 1)
        eval_groups = tally(ev, (a, b), y)
        ma, mb = tally(cal, (a,), y), tally(cal, (b,), y)
        ordinary = spherical = base = 0.
        counts = []
        for (first, second), (h, n) in sorted(eval_groups.items()):
            ha, na = ma[first,]
            hb, nb = mb[second,]
            counts.extend((na, nb))
            p, q = (ha + .5) / (na + 1), (hb + .5) / (nb + 1)
            mid = (p + q) / 2
            angle = sin((asin(sqrt(p)) + asin(sqrt(q))) / 2) ** 2
            def squares(v):
                return h * (1 - v)**2 + (n - h) * v**2
            ordinary += squares(mid)
            spherical += squares(angle)
            base += squares(baseline)
        support = min(counts, default=0)
        details = "Calibration events/count by clue level 0,1: " + " and ".join(
            ",".join(f"{group[v,][0]}/{group[v,][1]}" for v in (0,1)) for group in (ma,mb))
        if support < 5 or len(ev) < 5:
            return finish("insufficient", "ordinary_minus_sphere_brier", None, support, details)
        ordinary, spherical, base = (v/len(ev) for v in (ordinary,spherical,base))
        diff = ordinary - spherical
        return finish("tie" if abs(diff) <= 1e-12 else sign(diff),
                      "ordinary_minus_sphere_brier", diff, support,
                      f"Ordinary {ordinary:.12g}, sphere {spherical:.12g}, frequency {base:.12g}. {details}.")

    if kind == "resolve":
        others = tuple(i for i in range(5) if i != a)
        groups = tally(ev, (*others, a), y)
        parents = sorted({k[:-1] for k in groups})
        eligible, resolved, examples = 0, 0, []
        for parent in parents:
            (h0, n0), (h1, n1) = (groups[parent+(v,)] for v in (0, 1))
            if min(n0, n1) < 5 or h0+h1 in (0,n0+n1):
                continue
            eligible += 1
            pure = (h0 == 0 and h1 == n1) or (h0 == n0 and h1 == 0)
            resolved += int(pure)
            examples.append((not pure, parent, f"{h0}/{n0} and {h1}/{n1}"))
        details = f"{resolved} resolved among {eligible} eligible mixed parents."
        if examples:
            _, key, detail = min(examples)
            details += f" Other clues in catalog order {''.join(map(str,key))}, child event counts {detail}."
        return finish(("yes" if resolved else "no") if eligible else "insufficient",
                      "resolved_parents", resolved if eligible else None, eligible, details)

    groups = tally(ev, (a,) if b is None else (a, b), y)
    cells = {"rate":[(0,), (1,)], "joint":[(1,1), (1,0), (0,1)],
             "reversal":[(0,0), (1,0), (0,1), (1,1)]}[kind]
    counts = [groups[k] for k in cells]
    support = min(n for h,n in counts)
    detail = ", ".join(f"{''.join(map(str,k))} = {h}/{n}" for k,(h,n) in zip(cells,counts))
    metric = {"rate":"rate_difference", "joint":"smaller_joint_advantage",
              "reversal":"negative_product_of_conditional_differences"}[kind]
    if support < 5:
        return finish("insufficient", metric, None, support, detail)
    rates = [Fraction(h,n) for h,n in counts]
    if kind == "rate":
        value = rates[1] - rates[0]
    elif kind == "joint":
        value = rates[0] - max(rates[1:])
    else:
        d0, d1 = rates[1]-rates[0], rates[3]-rates[2]
        value = -d0*d1
        detail += f". Conditional differences {float(d0):+.6g} and {float(d1):+.6g}."
    return finish(sign(value), metric, value, support, detail)

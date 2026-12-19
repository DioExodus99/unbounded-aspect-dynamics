"""Exact synthetic checks for four drive levels with unknown drifting leaks.
Run with Python 3.10+ and assertions enabled. No input files or external packages.
"""
import csv
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

DIR = Path(__file__).resolve().parent

def write(filename, headings, rows):
    with (DIR / filename).open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(headings.split())
        writer.writerows(rows)

def moments(group, degree):
    return tuple(sum(t**i for t in group) for i in range(degree + 1))

def partitions(n):
    # Equal cardinality already forces a multiple of four. Every eligible
    # group must have one quarter of each time moment of the entire record.
    target = moments(range(n), 2)
    groups = [g for g in combinations(range(n), n//4)
              if tuple(4*v for v in moments(g, 2)) == target]

    def cover(left):
        if not left:
            yield ()
            return
        # The group containing the least uncovered time goes first.
        # Each unlabelled partition appears exactly once.
        for g in groups:
            if min(left) in g and left.issuperset(g):
                for tail in cover(left.difference(g)):
                    yield (g,) + tail

    return groups, list(cover(set(range(n))))

def schedule(groups):
    lookup = {t: j for j, group in enumerate(groups) for t in group}
    assert len(lookup) == 4*len(groups[0])
    return tuple(lookup[t] for t in range(len(lookup)))

def label_moments(order, degree):
    return [moments([t for t, code in enumerate(order) if code == j], degree)
            for j in range(4)]

def fit(z0, z1, z2):
    a, b = z0-z1, z1-z2
    if not 0 < b < a:
        raise ValueError("Outside the positive, decaying response model")
    return (a*a/(a-b), b/a, z2-b*b/a)

def response(order, mode):
    """Rates in fmol/s. Net sodium is positive outward, potassium inward."""
    n = len(order)
    for t, j in enumerate(order):
        x = t-Q(n-1, 2)
        u = x*x-Q(n*n-1, 12)
        # Scale the curvature on the longer sequence to keep the example mild.
        scale = Q(24, n)
        na = 5+x*scale/16 + u*scale**2/128
        k = 6-x*scale/32 + u*scale**2/64
        decay = 8*Q(1, 2)**j
        pump = decay
        if mode == "floor5":
            pump += 5
            na += 5
            k += 5
        elif mode == "constant_pump":
            pump = Q(8)
            na += 8-decay
            k += 8-decay
        elif mode == "level3_change":
            if j == 3:
                pump += Q(1, 4)
        elif mode == "cubic":
            na += (x*scale)**3/1024
        elif mode != "base":
            raise ValueError(mode)
        assert min(pump, na, k) >= 0
        yield (t, j, pump, 3*na, 2*k, 3*(pump-na), 2*(pump-k))

def means(rows, col, divisor):
    return tuple(sum(r[col] for r in rows if r[1] == j)/(divisor*(len(rows)//4))
                 for j in range(4))

def main():
    search = []
    for n in range(4, 25, 4):
        groups, covers = partitions(n)
        search.append((n, len(groups), len(covers)))
    assert search == [(4,0,0),(8,0,0),(12,0,0),(16,2,0),(20,0,0),(24,24,1)]
    write("search.csv", "slots eligible_groups unlabelled_partitions", search)
    order = schedule(covers[0])
    reverse_pair = order + order[::-1]
    assert label_moments(order, 2) == [(6,69,1081)]*4
    assert len(set(label_moments(order, 3))) == 4
    assert len(set(label_moments(reverse_pair, 3))) == 1

    ledger, results = [], []
    cases = ("base", "floor5", "constant_pump", "level3_change", "cubic")
    for design in [order, reverse_pair]:
        for mode in cases:
            rows = list(response(design, mode))
            ledger.extend((len(design), mode, *row) for row in rows)
            observed = [row[5:] for row in rows]
            if mode == "base":
                baseline = observed
            if mode in ("floor5", "constant_pump"):
                assert observed == baseline
            for channel, column, divisor, mean_leak in (("Na", 5, 3, 5), ("K", 6, 2, 6)):
                z = means(rows, column, divisor)
                c, r, pred = fit(*z[:3])
                err = z[3]-pred
                if mode=="cubic" and design==order and channel=="Na":
                    assert err == -Q(55863,267328) and c != 8
                else:
                    assert (c, r, pred) == (8, Q(1,2), 1-mean_leak)
                    assert err == (Q(1,4) if mode=="level3_change" else 0)
                results.append((len(design), mode, channel, *z, c, r, pred, err))
    write("records.csv", "slots scenario time label pump Na_leak K_leak Na_net_out K_net_in", ledger)
    write("recovery.csv", "slots scenario channel z0 z1 z2 z3 fitted_C fitted_r predicted_z3 actual_minus_prediction", results)

    # Once C, r are known, each normalized sample reveals L(t)-F.
    # Bound F using nonnegativity at each time and two hypothetical mean caps.
    rows = list(response(order, "base"))
    constraints = []
    for column, divisor in [(5,3),(6,2)]:
        c, r, _ = fit(*means(rows, column, divisor)[:3])
        excess = [c*r**row[1]-row[column]/divisor for row in rows]
        constraints.append((max(Q(0), -min(excess)), sum(excess)/len(excess)))
    assert constraints == [(0,5), (0,6)]
    ranges = []
    for ceiling in (5,6,8,11):
        low = max(v[0] for v in constraints)
        high = min(ceiling-v[1] for v in constraints)
        state = "empty" if high<low else "unique" if high==low else "interval"
        ranges.append([ceiling,low,high,state])
    assert [s[-1] for s in ranges] == ["empty","unique","interval","interval"]
    write("floor.csv", "assumed_mean_cap lower_constraint upper_constraint status", ranges)

    # Two allowed responses that an inaccurate device could confuse.
    nearby = []
    for c, r, ell in [(8, Q(99,100), 5), (16, Q(199,200), 13)]:
        z = tuple(c*r**j - ell for j in range(4))
        assert fit(*z[:3]) == (c, r, z[3])
        nearby.append([c,r,ell,*z])
    changes = [y-x for x,y in zip(nearby[0][3:], nearby[1][3:])]
    assert changes == [0,0,-Q(4,10000),-Q(1194,1000000)]
    assert max(map(abs,changes)) < Q(12,10000)
    write("sensitivity.csv", "C r normalized_leak z0 z1 z2 z3", nearby)
    print("Exact checks passed. Shortest equal-weight quadratic schedule", len(order))
    print("Label sequence", " ".join(map(str,order)))
    print("Verified", len(ledger), "synthetic slot rows and", len(results), "channel fits.")
    print("The constant pump reproduces both complete traces in both designs.")
    print("Cubic Na residual", float(-Q(55863,267328)), "then zero with reversal.")
    print("Largest normalized reading difference for C=8 versus 16", float(max(map(abs, changes))))

if __name__ == "__main__":
    main()

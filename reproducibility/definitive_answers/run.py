"""Test what is logically determined by counts, bounded angles and two archived trial fields."""
import argparse
from collections import defaultdict
import csv
from decimal import Decimal
import gzip
import hashlib
from itertools import combinations, product
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"reproducibility/ion_shape"))
from compress import decode
from shape import coordinates, shell_at


def write_rows(path, rows):
    with path.open("w") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def bounds(n, before, after):
    if not (0 <= before <= n and 0 <= after <= n):
        raise ValueError("Inconsistent water count")
    smaller = min(before, after)
    min_shared = max(0, before+after-n)
    return 0, smaller-min_shared


def binary_search_depth(lo, hi, truth):
    steps = 0
    while lo < hi:
        cut = (lo+hi+1)//2
        if truth >= cut:
            lo = cut
        else:
            hi = cut-1
        steps += 1
    assert lo == truth
    return steps


def water(out):
    with TemporaryDirectory() as folder:
        traj = Path(folder)/"coords"
        traj.write_bytes(decode(ROOT/"results/ion_shape/trajectory.uad.xz"))
        frames = coordinates(traj)
    n = len(frames[0]["ox"])
    with gzip.open(ROOT/"results/ion_shape/cases.tsv.gz","rt") as f:
        cases = [r for r in csv.DictReader(f,delimiter="\t") if Decimal(r["cutoff_A"])==Decimal("3.2")]
    rows, groups = [], defaultdict(list)
    for r in cases:
        t,na,cl = map(int,(r["frame"],r["sodium"],r["chloride"]))
        oxygen_sets = []
        for frame in (frames[t-1],frames[t]):
            i = frame["na"].tolist().index(na)
            j = frame["cl"].tolist().index(cl)
            indices = shell_at(frame,i,j,3.2)[3]
            oxygen_sets.append({int(frame["ox"][k]) for k in indices})
        old, new = oxygen_sets
        a,b,k = len(old),len(new),len(old&new)
        m = min(a,b)-k
        assert (a,b,k,m)==tuple(map(int,(r["past_count"],r["present_count"],r["stayed"],r["replacement"])))
        lo,hi = bounds(n,a,b)
        assert lo<=m<=hi
        group = "primary" if r["prior_phase"] else "other_late"
        item = dict(sample=group,frame=t,sodium=na,chloride=cl,before=a,after=b,lower=lo,upper=hi,
                    actual_replaced=m,actual_retained=k,old_ids=",".join(map(str,sorted(old))) or "-",
                    new_ids=",".join(map(str,sorted(new))) or "-",
                    worst_adaptive_questions=hi.bit_length())
        rows.append(item)
        if group=="primary" and a==b and a>0:
            groups[(na,cl,a,b)].append(item)
    write_rows(out/"water_cases.tsv",rows)
    examples = []
    for key, group in sorted(groups.items()):
        no = next((r for r in group if r["actual_replaced"]==0),None)
        yes = next((r for r in group if r["actual_replaced"]>0),None)
        if no and yes:
            examples = [no,yes]
            break
    if not examples:
        raise ValueError("No contrasting equal-count pair for the chosen comparison")
    write_rows(out/"water_witness.tsv",examples)
    summary = []
    for sample in ("primary","other_late","all_late"):
        subset = [r for r in rows if sample=="all_late" or r["sample"]==sample]
        exact = sum(r["lower"]==r["upper"] for r in subset)
        summary.append(dict(sample=sample,n=len(subset),available_oxygen_ids=n,unique_from_counts=exact,
                            ambiguous_from_counts=len(subset)-exact,resolved_with_overlap=len(subset),
                            equal_counts=sum(r["before"]==r["after"] for r in subset),
                            equal_and_swapped=sum(r["before"]==r["after"] and r["actual_replaced"]>0 for r in subset),
                            maximum_binary_depth=max(r["worst_adaptive_questions"] for r in subset)))
    write_rows(out/"water_summary.tsv",summary)


def altered_answers(clean, flips, erase):
    places = range(len(clean))
    for e in range(erase+1):
        for erased in combinations(places,e):
            left = [i for i in places if i not in erased]
            for k in range(flips+1):
                for flipped in combinations(left,k):
                    reply = list(clean)
                    for i in erased:
                        reply[i] = "?"
                    for i in flipped:
                        reply[i] = str(1-int(reply[i]))
                    yield "".join(reply)


def probes(out):
    rows = []
    for width in range(1,8):
        values = range(width+1)
        depth = max(binary_search_depth(0,width,v) for v in values)
        assert depth==width.bit_length()
        for flips,erase in ((0,0),(0,1),(1,0),(1,1)):
            repeats = 2*flips+erase+1
            thresholds = [k for k in range(1,width+1) for _ in range(repeats)]
            clean = ["".join(str(int(v>=k)) for k in thresholds) for v in values]
            owner = {}
            for v in values:
                for reply in altered_answers(clean[v],flips,erase):
                    assert owner.setdefault(reply,v)==v
            # Remove one copy of each threshold in turn. Adjacent values now admit
            # the same reply under the specified error and erasure budgets.
            for i in range(width):
                skip = i*repeats
                left = clean[i][:skip]+clean[i][skip+1:]
                right = clean[i+1][:skip]+clean[i+1][skip+1:]
                assert set(altered_answers(left,flips,erase)).intersection(altered_answers(right,flips,erase))
            rows.append(dict(possible_values=width+1,wrong_answers=flips,marked_erasures=erase,
                             adaptive_noiseless_depth=depth,minimum_fixed_thresholds=len(thresholds),
                             verified_distinct_received_strings=len(owner)))
    write_rows(out/"probe_costs.tsv",rows)


def controls(out):
    rows = []
    for n in range(8):
        observed = defaultdict(set)
        for a,b in product(range(1<<n), repeat=2):
            sizes = (a.bit_count(),b.bit_count())
            observed[sizes].add(min(sizes)-(a&b).bit_count())
        for (a,b), vals in observed.items():
            lo,hi = bounds(n,a,b)
            assert vals==set(range(lo,hi+1))
        rows.append(dict(pool=n,ordered_set_pairs=4**n,distinct_count_pairs=len(observed)))
    write_rows(out/"finite_controls.tsv",rows)


def pump(out):
    with (ROOT/"results/pump_state/phases.tsv").open() as f:
        values = [(Decimal(r["angle_deg"]),r["phase"]) for r in csv.DictReader(f,delimiter="\t")]
    low,plow = min(values)
    high,phigh = max(values)
    threshold = (high-low)/2
    rows = []
    for eps in (Decimal(20),threshold,Decimal(25)):
        assert high-low+2*eps<180  # All arcs fit in a common unwrapped chart.
        left = max(a-eps for a,_ in values)
        right = min(a+eps for a,_ in values)
        assert (left,right)==(high-eps,low+eps)
        exists = left<=right
        if exists:
            for a in (left,(left+right)/2,right):
                assert all(min(abs(a-x)%360, 360-(abs(a-x)%360))<=eps for x,_ in values)
        rows.append(dict(tolerance_deg=eps,n=len(values),existence="yes" if exists else "no",
                         number_of_solutions="none" if not exists else "one" if left==right else "continuum",
                         feasible_low_deg=left if exists else "-",feasible_high_deg=right if exists else "-",
                         angle_26_admissible="yes" if left<=26<=right else "no",
                         extreme_low_phase=plow,extreme_high_phase=phigh))
    write_rows(out/"angle_answers.tsv",rows)


def vision(out):
    with (ROOT/"results/focal_view/phases.tsv").open() as f:
        rows = [r for r in csv.DictReader(f,delimiter="\t") if r["branch"]=="human"]
    groups = defaultdict(list)
    for r in rows:
        groups[(int(r["present"]),int(r["y"]))].append(int(r["phase"]))
    assert len(rows)==500
    write_rows(out/"visibility_answers.tsv",
               [dict(target_present=p,reported_seen=s,n=len(ids),example_phase=min(ids))
                for (p,s),ids in sorted(groups.items())])


def quantifiers(out):
    centers = (0,120,240)
    rows = []
    # Endpoints are at integer degrees. Checking all endpoints and midpoint
    # representatives of every open degree interval covers the continuous circle.
    for count in (1,2,3):
        for subset in combinations(centers,count):
            angles = [d/2 for d in range(720) if all(min(abs(d/2-c),360-abs(d/2-c))<=60 for c in subset)]
            rows.append(dict(centers=",".join(map(str,subset)), shared_answer_exists=int(bool(angles)),
                             feasible_sample_points=len(angles),
                             example_direction_deg=angles[0] if angles else "-"))
    assert all(r["shared_answer_exists"] for r in rows[:-1]) and not rows[-1]["shared_answer_exists"]
    write_rows(out/"circle_quantifiers.tsv",rows)


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    water(out)
    pump(out)
    vision(out)
    probes(out)
    controls(out)
    quantifiers(out)
    names = ("angle_answers","circle_quantifiers","finite_controls","probe_costs","visibility_answers","water_cases","water_summary","water_witness")
    checks = [f"{hashlib.sha256((out/(n+'.tsv')).read_bytes()).hexdigest()}  {n}.tsv\n" for n in names]
    (out/"SHA256SUMS").write_text("".join(checks))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("output",type=Path)
    main(p.parse_args().output)

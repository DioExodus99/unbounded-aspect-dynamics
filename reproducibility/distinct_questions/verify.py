"""Independent case-level verifier. Does not import the scorer or panel builders."""
import argparse
import csv
import gzip
import hashlib
import json
import re
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import isclose, sqrt
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
NAMES = ("yes","no","tie","insufficient")


def read_tsv(path):
    with (gzip.open(path,"rt") if path.suffix==".gz" else path.open()) as f:
        return list(csv.DictReader(f,delimiter="\t"))


def classify(v):
    return "yes" if v>0 else "no" if v<0 else "tie"


def recompute(t, cal, ev):
    a, y = int(t["a"]),int(t["target"])
    b = int(t["b"]) if t["b"] else None
    def mass(r):
        if "count" in r:
            return int(r[f"events{y}"]),int(r["count"])
        return int(r["outcomes"][y]),1
    def count(filters, sample=ev):
        h=n=0
        for r in sample:
            if all(int(r["clues"][i])==v for i,v in filters):
                hits,total=mass(r)
                h+=hits
                n+=total
        return h,n
    kind = t["kind"]
    if kind in ("rate","joint","reversal"):
        if kind=="rate":
            cells = [count([(a,1)]),count([(a,0)])]
        else:
            pairs = [(1,1),(0,1),(1,0)] if kind=="joint" else [(0,0),(0,1),(1,0),(1,1)]
            cells = [count([(a,i),(b,j)]) for i,j in pairs]
        support = min(n for h,n in cells)
        if support<5:
            return "insufficient",None,support
        f = [Fraction(h,n) for h,n in cells]
        if kind=="rate":
            v = f[0]-f[1]
        elif kind=="joint":
            v = min(f[0]-f[1],f[0]-f[2])
        else:
            v = (f[2]-f[0])*(f[1]-f[3])
        return classify(v), v, support

    if kind in ("necessary","sufficient"):
        h0,n0=count([(a,0)])
        h1,n1=count([(a,1)])
        wrong = h0 if kind=="necessary" else n1-h1
        n = wrong+h1
        if t.get("witness") and "case" in ev[0]:
            r = next(r for r in ev if r["case"]==t["witness"])
            pattern = (r["clues"][a],r["outcomes"][y])
            expected = ("0","1") if kind=="necessary" else ("1","0")
            assert pattern == (expected if wrong else ("1","1"))
        elif "witness" in t and "case" in ev[0]:
            assert n==0
        return ("no" if wrong else "yes" if n>=5 else "insufficient"),wrong,n

    if kind=="resolve":
        cells = defaultdict(lambda: [0,0])
        for r in ev:
            x = r["clues"]
            pair = cells[x[:a]+x[a+1:],x[a]]
            hits,n=mass(r)
            pair[0]+=hits
            pair[1]+=n
        eligible = successes = 0
        for key in {k for k,i in cells}:
            (h0,n0),(h1,n1) = cells[key,"0"],cells[key,"1"]
            if min(n0,n1)>=5 and 0<h0+h1<n0+n1:
                eligible += 1
                successes += int(h0 in (0,n0) and h1 in (0,n1))
        if not eligible:
            return "insufficient",None,0
        return ("yes" if successes else "no"),successes,eligible

    assert kind=="geometry"
    by = {}
    for i in (a,b):
        for v in (0,1):
            h,n=count([(i,v)],cal)
            by[i,str(v)]=((h+.5)/(n+1),n)
    floor = min(by[i,r["clues"][i]][1] for r in ev for i in (a,b))
    n_eval = sum(mass(r)[1] for r in ev)
    if floor<5 or n_eval<5:
        return "insufficient",None,floor
    total = [0.,0.,0.]
    h,n = count([],cal)
    for r in ev:
        p,q = (by[i,r["clues"][i]][0] for i in (a,b))
        events,weight = mass(r)
        # cos(alpha+beta) identity, without inverse trigonometric functions.
        angular = (1-sqrt((1-p)*(1-q))+sqrt(p*q))/2
        for j,k in enumerate(((p+q)/2,angular,(h+.5)/(n+1))):
            total[j] += events*(1-k)**2 + (weight-events)*k**2
    scores = [z/n_eval for z in total]
    if "evidence" in t:
        published = re.match(r"Ordinary ([^,]+), sphere ([^,]+), frequency ([0-9.eE+-]+)\. ",t["evidence"])
        assert published and all(abs(x-float(v))<2e-12 for x,v in zip(scores,published.groups()))
    d = scores[0]-scores[1]
    return ("tie" if abs(d)<=1e-12 else classify(d)),d,floor


def check_circle(rows):
    orbits = set()
    for r in rows:
        mask = int(r["case"],16)
        s = {i for i in range(12) if mask & (1<<i)}
        rotated = {frozenset((i+j)%12 for i in s) for j in range(12)}
        assert orbits.isdisjoint(rotated)
        orbits.update(rotated)
        # All arc boundaries are marked grid angles. Test every boundary and open gap midpoint.
        misses = [sum(min((2*i-d)%24,(d-2*i)%24)>4 for i in s) for d in range(24)]
        assert r["outcomes"]==f"{int(min(misses)==0)}{int(min(misses)==1)}"
    assert len(orbits)==4095


def check_machines(rows):
    labeled = set()
    for r in rows:
        key = tuple(map(int,r["case"]))
        a,b,answer = key[:3],key[3:6],key[6:]
        # Rename each canonical state and check coverage of the full raw space.
        orbit = set()
        for pi in permutations(range(3)):
            def permute(seq,action):
                new = [0]*3
                for i in range(3):
                    new[pi[i]]=pi[seq[i]] if action else seq[i]
                return tuple(new)
            orbit.add(permute(a,True)+permute(b,True)+permute(answer,False))
        assert labeled.isdisjoint(orbit)
        labeled.update(orbit)
        def permits(states):
            return not ({1,2} <= {answer[i] for i in states})
        def reaches_conflict(start):
            seen,stack=set(),[start]
            while stack:
                group=stack.pop()
                if group in seen:
                    continue
                seen.add(group)
                if not permits(group):
                    return True
                stack.extend(frozenset(op[i] for i in group) for op in (a,b))
            return False
        full=frozenset(range(3))
        future = any(permits(full-{i}) and reaches_conflict(full-{i}) for i in full)
        assert r["outcomes"]==f"{int(not reaches_conflict(full))}{int(future)}"
    assert len(labeled)==3**9


def check_probes(rows):
    assert {int(r["case"],16) for r in rows} == set(range(1,8192))
    def truths(m):
        return [m>=i for i in range(1,8)]+[m%2==0,m in (2,3,6,7),2<=m<=5,m%3==0,m in (2,3,5,7),m in (0,7)]
    words = [sum(2**i for i,v in enumerate(truths(m)) if v) for m in range(8)]
    for r in rows:
        mask=int(r["case"],16)
        bits=[1<<i for i in range(13) if mask & (1<<i)]
        selected = [w & mask for w in words]
        exact = all(len({w & ~bit for w in selected})==8 for bit in bits)
        def corrupted(w):
            return {w}|{w ^ bit for bit in bits}
        none = corrupted(selected[0])
        binary = all(none.isdisjoint(corrupted(w)) for w in selected[1:])
        assert r["outcomes"]==f"{int(exact)}{int(binary)}"


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=ROOT/"results/distinct_questions")
    p.add_argument("--cells-only",action="store_true",help="Score using only compressed counts and the registered questions.")
    p.add_argument("--phase",type=int,choices=range(19173,20173),metavar="19173..20172",help="Select one question with --cells-only.")
    args=p.parse_args()
    out=args.output
    registered=read_tsv(Path(__file__).with_name("registered_questions.tsv"))
    compressed=defaultdict(list)
    for row in read_tsv(out/"compressed_cells.tsv"):
        compressed[row["domain"],row["split"]].append(row)
    def from_counts(t):
        return recompute(t,compressed[t["domain"],"cal"],compressed[t["domain"],"eval"])
    if args.cells_only:
        print("phase\tdecision\tmetric_value\tsupport")
        for t in registered:
            if args.phase is None or int(t["phase"])==args.phase:
                d,v,n=from_counts(t)
                print(t["phase"],d,"" if v is None else float(v),n,sep="\t")
        return
    if args.phase:
        p.error("--phase requires --cells-only")
    tests=read_tsv(out/"tests.tsv")
    assert len(registered)==len(tests)==len({t["question"] for t in tests})==1000
    signatures=set()
    rows=defaultdict(list)
    for r in read_tsv(out/"case_ledger.tsv.gz"):
        rows[r["domain"]].append(r)
    for domain,panel in rows.items():
        assert len({r["case"] for r in panel})==len(panel) and all(len(r["clues"])==5 and len(r["outcomes"])==2 for r in panel)
    check_circle(rows["circle"])
    check_machines(rows["machine"])
    check_probes(rows["probes"])
    with ZipFile(out/"phase_cards.zip") as archive:
        assert len(archive.namelist())==1000
        for num,(t,plan) in enumerate(zip(tests,registered),19173):
            assert int(t["phase"])==num and all(t[k]==v for k,v in plan.items())
            sig=(t["domain"],t["target"],t["kind"],tuple(sorted(i for i in (t["a"],t["b"]) if i)))
            assert sig not in signatures
            signatures.add(sig)
            panel=rows[t["domain"]]
            cal,ev=([r for r in panel if r["split"]==s] for s in ("cal","eval"))
            decision,metric,support=recompute(t,cal,ev)
            dc,vc,nc=from_counts(plan)
            assert (dc,nc)==(decision,support)
            assert (vc is None and metric is None) or (vc is not None and metric is not None and isclose(float(vc),float(metric),abs_tol=2e-13))
            assert (decision,support)==(t["decision"],int(t["support"])),num
            assert (metric is None and t["value"]=="") or (metric is not None and isclose(float(metric),float(t["value"]),abs_tol=2e-13,rel_tol=1e-12)),num
            assert (len(cal),len(ev))==(int(t["calibration"]),int(t["evaluation"]))
            body=archive.read(f"phase_{num}.md").decode()
            assert t["question"] in body and t["evidence"] in body and all(f"| {word} |" in body for word in ("Who","What","Where","Why","When","How","If","Can"))
    for k in ("domain","kind"):
        for r in read_tsv(out/f"{k}_summary.tsv"):
            c=Counter(t["decision"] for t in tests if t[k]==r[k])
            assert all(c[name]==int(r[name]) for name in NAMES)
    for line in (out/"SHA256SUMS").read_text().splitlines():
        sha,name=line.split("  ")
        assert hashlib.sha256((out/name).read_bytes()).hexdigest()==sha
    print("Verified 1,000 distinct specifications, decisions, scores, support counts and phase cards.")
    print("Recovered all 1,000 decisions, numerical scores and supports from compressed counts alone.")
    print("Verified 4,095 circle configurations, 19,683 labeled machines and 8,191 corruption-tested probe panels.")


if __name__=="__main__":
    main()

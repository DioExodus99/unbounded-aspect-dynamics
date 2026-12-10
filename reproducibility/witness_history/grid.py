"""Enumerate two-inspection histories and the value of each permitted question."""
import argparse
from collections import defaultdict
import csv
import gzip
import io
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "taste_repeats"))
from analyze import sphere

DATA = HERE.parents[1] / "results/assistant_comparison/witness_history"
FIRST = 70205
VIEWS = ("closed", "counts", "recent", "named")
TARGETS = ("Mira searches right", "both search together")
QUESTIONS = (
    "Can the record beat the best constant prediction",
    "When does the record guarantee the answer",
    "Where can two independent histories with matching records require opposite answers",
    "If an error costs three abstentions, how often is answering strictly worthwhile",
    "Granted one attendance question, how much could a reader improve accuracy",
)
AUDIT = ("00", "01", "10", "11")


def scenes():
    for start, d1, d2, a1, a2 in product(range(2), range(2), range(2), range(4), range(4)):
        first, second = start ^ d1, start ^ d1 ^ d2
        m1, t1, m2, t2 = a1&1, a1>>1, a2&1, a2>>1
        mira = second if m2 else first if m1 else start
        teo = second if t2 else first if t1 else start
        path = (start, first, second)
        views = ((), path+(m1+t1,m2+t2), path+(a2,), path+(a1,a2))
        yield d1, d2, a1, a2, views, (mira, int(mira==teo)), (m1,t1,m2,t2)


def cells(events, p, q, r, vi, ti):
    # A bucket holds the total weight per target and the yes-query weight per target.
    groups = [defaultdict(lambda: [0]*10) for _ in range(5)]
    for d1,d2,a1,a2,views,targets,queries in events:
        w = (p if d1 else 10-p)*(q if d2 else 10-q)
        for mask in (a1,a2):
            w *= r if mask in (0,3) else 4-r
        if not w:
            continue
        y = targets[ti]
        for g in (groups[0],groups[1+2*d1+d2]):
            bucket = g[views[vi]]
            bucket[y] += w
            for i,yes in enumerate(queries):
                if yes:
                    bucket[2+2*i+y] += w
    return groups


def evaluate(group):
    n = sum(a[0]+a[1] for a in group.values())
    correct = total_yes = cert_yes = cert_no = collisions = opposite = 0
    ans_yes = ans_no = augmented = 0
    chosen = [0]*4
    for a in group.values():
        no, yes = a[:2]
        count = no+yes
        correct += max(no,yes)
        total_yes += yes
        cert_yes += count if not no else 0
        cert_no += count if not yes else 0
        collisions += count*count
        opposite += 2*no*yes
        ans_yes += count if 3*no < count else 0
        ans_no += count if 3*yes < count else 0
        query_hits = []
        for i in range(4):
            y0,y1 = a[2+2*i:4+2*i]
            query_hits.append(max(y0,y1)+max(no-y0,yes-y1))
        best = max(query_hits)
        augmented += best
        chosen[query_hits.index(best)] += count
    components = [(correct/n,max(total_yes,n-total_yes)/n), (cert_yes/n,cert_no/n),
                  (opposite/n**2,collisions/n**2), (ans_yes/n,ans_no/n), (augmented/n,correct/n)]
    return components, [c/n for c in chosen]


def metric(i, pair):
    x,y = pair
    if i == 2:
        return x/y
    if i in (1,3):
        return x+y
    return x-y


def fmt(x):
    return format(float(x), ".12g")


def records():
    events = list(scenes())
    phase = FIRST
    for p,q,r,vi,ti in product((1,3,5,7,9),(1,3,5,7,9),range(5),range(4),range(2)):
        calculations = [evaluate(g) for g in cells(events,p,q,r,vi,ti)]
        root = phase
        for i, stem in enumerate(QUESTIONS):
            v, target = VIEWS[vi], TARGETS[ti]
            subject = f"“{target}” using {v} access, with first/second switch rates {p/10:g}/{q/10:g} and shared-or-empty attendance rate {r/4:g}"
            question = f"{stem} for {subject}?"
            ab = calculations[0][0][i]
            x,y,z = sphere(*ab)
            assert abs(x*x+y*y+z*z-1)<1e-12 and max(abs(x/(1-z)-ab[0]),abs(y/(1-z)-ab[1]))<1e-12
            row = dict(phase=phase,parent=root if i else "design",p=p/10,q=q/10,r=r/4,view=v,target=target,node=i+1,question=question,
                       first=fmt(ab[0]),second=fmt(ab[1]),score=fmt(metric(i,ab)))
            for label, calc in zip(AUDIT,calculations[1:]):
                row["switch_"+label] = fmt(metric(i,calc[0][i]))
            row.update(chart_x=fmt(x),chart_y=fmt(y),chart_z=fmt(z))
            for j,name in enumerate(("ask_M1","ask_T1","ask_M2","ask_T2")):
                row[name] = fmt(calculations[0][1][j]) if i == 4 else ""
            yield row
            phase+=1


def save():
    rows = list(records())
    assert len(rows)==len({r["question"] for r in rows})==5000
    for i in range(0,5000,250):
        chunk=rows[i:i+250]
        buffer=io.StringIO()
        w=csv.DictWriter(buffer,fieldnames=chunk[0],delimiter="\t",lineterminator="\n")
        w.writeheader()
        w.writerows(chunk)
        file=DATA/f'phases_{chunk[0]["phase"]}_{chunk[-1]["phase"]}.tsv.gz'
        file.write_bytes(gzip.compress(buffer.getvalue().encode(),mtime=0))
    primary=[r for r in rows if r["p"]==r["q"]==r["r"]==.5]
    (DATA/"primary.json").write_text(json.dumps(primary,indent=2)+"\n")
    print("verified unique phase questions:",len(rows))


def read(phase):
    if not FIRST<=phase<FIRST+5000:
        raise ValueError("Use phases 70205–75204")
    start=FIRST+(phase-FIRST)//250*250
    with gzip.open(DATA/f"phases_{start}_{start+249}.tsv.gz","rt") as f:
        row=next(r for r in csv.DictReader(f,delimiter="\t") if int(r["phase"])==phase)
    for k,v in row.items():
        if v!="":
            print(k,v)
    print("Who has a history? Both Mira and Teo saw the start.")
    print("What is being predicted?", row["target"])
    print("Where can the reader look?",row["view"],"as defined in the protocol")
    print("Why can several answers fit? Erasing a witness name can merge distinguishable histories.")
    print("When did the token move? The four switch_* scores condition on neither, second only, first only, or both.")
    print("How could the reader resolve ambiguity? Ask about one person's attendance at one check.")
    print("If asking cannot improve the best guess, do the probabilities still change? Inspect certainty and collisions in the same family.")
    print("Can these labels show experience? They record where fictional people search under an explicit rule.")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--phase",type=int)
    args=ap.parse_args()
    if args.phase is None:
        save()
    else:
        read(args.phase)

"""Evaluate the four registered checks in one question series."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import asin, log, log1p, sin, sqrt

from series_plan import METHODS, OPS

ZERO=(0,0,0,0)  # cases, primary hits, companion hits, joint hits
TENTH=Fraction(1,10)


def total(cells):
    out=list(ZERO)
    for cell in cells:
        for i,v in enumerate(cell):
            out[i]+=v
    return tuple(out)


def display(c):
    return f"{c[1]}/{c[0]}"


def rate(c):
    return Fraction(c[1],c[0])


class Split:
    def __init__(self, grouped, a, b, op):
        self.rule=OPS[op]
        self.cells={}
        self.strata=defaultdict(lambda: [ZERO]*4)
        for bits,raw in grouped.items():
            x=2*int(bits[a])+int(bits[b])
            rest="".join(z for i,z in enumerate(bits) if i not in (a,b))
            self.strata[rest][x]=raw
            self.cells[bits]=raw
        self.pattern=[total(row[i] for row in self.strata.values()) for i in range(4)]
        self.gate=[total(c for i,c in enumerate(self.pattern) if self.rule[i]==v) for v in (0,1)]
        self.all=total(self.pattern)
        self.pairs=[(i,j) for i,j in combinations(range(4),2) if self.rule[i]==self.rule[j]]


@dataclass(frozen=True)
class Check:
    status: str
    metric: object
    support: int
    evidence: str


def measured(v,passed,n,detail):
    return Check("pass" if passed else "fail",v,n,detail)


def missing(n,detail):
    return Check("insufficient",None,n,detail)


def enrichment(c,e):
    def difference(s):
        g0,g1=s.gate
        support=min(g0[0],g1[0])
        detail=f"Rule absent {display(g0)}, present {display(g1)}."
        if support<5:
            return missing(support,detail)
        d=rate(g1)-rate(g0)
        return measured(d,d>0,support,detail)

    groups=[]
    for bits,row in e.strata.items():
        g0,g1=(total(c for i,c in enumerate(row) if e.rule[i]==v) for v in (0,1))
        w=min(g0[0],g1[0])
        if w>=3:
            groups.append((rate(g1)-rate(g0),w,g0[0]+g1[0]))
    coverage=sum(n for _,_,n in groups)
    dsc=f"{coverage}/{e.all[0]} cases across {len(groups)} matched strata."
    if 2*coverage>=e.all[0] and groups:
        v=sum(w*d for d,w,_ in groups)/sum(w for _,w,_ in groups)
        adjusted=measured(v,v>0,coverage,dsc)
    else:
        adjusted=missing(coverage,dsc)
    g0,g1=e.gate
    n=min(g0[0],g1[0])-1
    detail=f"One removal from {display(g0)} rule-absent and {display(g1)} rule-present cases."
    if n<5:
        deletion=missing(max(n,0),detail)
    else:
        wins=[]
        for v,g in enumerate(e.gate):
            for outcome,count in ((0,g[0]-g[1]),(1,g[1])):
                if count:
                    p=Fraction(g[1]-outcome,g[0]-1)
                    wins.append(p-rate(g0) if v else rate(g1)-p)
        worst=min(wins)
        deletion=measured(worst,worst>0,n,detail)
    return [difference(c),difference(e),adjusted,deletion]


def compression(c,e):
    def compare(s,flip=False):
        n=min(g[0] for g in s.pattern)
        details="Patterns 00,01,10,11 have "+", ".join(map(display,s.pattern))+"."
        if n<5:
            return missing(n,details)
        def varied(cell):
            n,h=cell[:2]
            return {Fraction(h,n),Fraction(min(h+1,n),n),Fraction(max(0,h-1),n)}
        candidates=[]
        for i,j in s.pairs:
            a,b=s.pattern[i],s.pattern[j]
            values=[abs(rate(a)-rate(b))]
            if flip:
                values.extend(abs(x-rate(b)) for x in varied(a))
                values.extend(abs(rate(a)-x) for x in varied(b))
            candidates.append((max(values),i,j))
        gap,i,j=max(candidates)
        return measured(gap,gap<=TENTH,n,details+f" Largest gap between {i:02b} and {j:02b}.")
    seen=set()
    coverage=0
    diffs=[]
    for bits,row in e.strata.items():
        used=set()
        for i,j in e.pairs:
            if min(row[i][0],row[j][0])>=5:
                seen.add((i,j))
                used.update((i,j))
                diffs.append((abs(rate(row[i])-rate(row[j])),bits,i,j,display(row[i]),display(row[j])))
        coverage+=sum(row[i][0] for i in used)
    detail=f"{coverage}/{e.all[0]} cases covered, {len(seen)}/{len(e.pairs)} merged pairs compared."
    if seen!=set(e.pairs) or 2*coverage<e.all[0]:
        matched=missing(coverage,detail)
    else:
        gap,bits,i,j,p,q=max(diffs)
        matched=measured(gap,gap<=TENTH,coverage,detail+f" Largest gap at {bits}, {i:02b} {p} vs {j:02b} {q}.")
    return [compare(c),compare(e),matched,compare(e,True)]


def smooth(cell):
    n,h=cell[:2]
    return (h+.5)/(n+1)


def loss_sum(cell,p,logarithmic=False):
    n,h=cell[:2]
    if logarithmic:
        return -h*log(p)-(n-h)*log1p(-p)
    return h*(1-p)**2+(n-h)*p*p


def sphere(c,e):
    def direction(src,dest):
        floor=min(x[0] for s in (src,dest) for x in s.gate)
        support=f"Source rule groups {display(src.gate[0])}, {display(src.gate[1])}. Destination {display(dest.gate[0])}, {display(dest.gate[1])}."
        if floor<5:
            return [missing(floor,support)]*2
        base=smooth(src.all)
        p=[smooth(g) for g in src.gate]
        ordinary=[(v+base)/2 for v in p]
        angular=[sin((asin(sqrt(v))+asin(sqrt(base)))/2)**2 for v in p]
        results=[]
        for logloss in (False,True):
            left,right=(sum(loss_sum(g,v,logloss) for g,v in zip(dest.gate,probs))/dest.all[0]
                        for probs in (ordinary,angular))
            gap=left-right
            results.append(measured(gap,gap>1e-12,floor,f"Ordinary {left:.10g}, sphere {right:.10g}. "+support))
        return results
    return direction(c,e)+direction(e,c)


def erasure(c,e):
    rates=[smooth(g) for g in c.gate]
    baseline=smooth(c.all)
    floor=min(*(g[0] for g in c.gate),e.all[0])
    base_loss=loss_sum(e.all,baseline)/e.all[0]
    table=[rates[c.rule[x]] for x in range(4)]
    estimates=[table]
    floors=[floor]
    for visible in (lambda x:x%2,lambda x:x//2):
        probs={}
        counts={}
        for bit in range(2):
            ids=[x for x in range(4) if visible(x)==bit]
            n=sum(c.pattern[x][0] for x in ids)
            probs[bit]=sum(c.pattern[x][0]*table[x] for x in ids)/n if n else .5
            counts[bit]=n
        estimates.append([probs[visible(x)] for x in range(4)])
        floors.append(min([floor]+[counts[visible(x)] for x,g in enumerate(e.pattern) if g[0]]))
    errors=[sum(loss_sum(cell,probs[i]) for i,cell in enumerate(e.pattern))/e.all[0] for probs in estimates]
    adverse=0.
    for i,cell in enumerate(e.pattern):
        n,h=cell[:2]
        p,q=estimates[1][i],estimates[2][i]
        adverse+=h*(1-min(p,q))**2+(n-h)*max(p,q)**2
    errors.append(adverse/e.all[0])
    floors.append(min(floors[1:]))
    results=[]
    for value,n in zip(errors,floors):
        detail=f"Frequency Brier {base_loss:.10g}, rule Brier {value:.10g}. Evaluation N={e.all[0]}."
        results.append(measured(base_loss-value,base_loss-value>1e-12,n,detail)
                       if n>=5 else missing(n,f"Smallest required support {n}. Evaluation N={e.all[0]}."))
    return results


def overlap(c,e):
    def bounds(s,fine):
        rows=[row[i] for row in s.strata.values() for i in range(4) if s.rule[i]] if fine else [s.gate[1]]
        n,h,_,actual=total(rows)
        lo=sum(max(0,p+q-k) for k,p,q,_ in rows)
        hi=sum(min(p,q) for k,p,q,_ in rows)
        assert lo<=actual<=hi
        detail=f"Joint count {lo}..{hi}, actual {actual}, among {h} primary events in {n} rule-positive cases."
        if h<5:
            return missing(h,detail)
        width=Fraction(hi-lo,h)
        return measured(width,width<=TENTH,h,detail)
    return [bounds(c,False),bounds(e,False),bounds(c,True),bounds(e,True)]


SCORERS={f.__name__:f for f in (enrichment,compression,sphere,erasure,overlap)}


def decide(checks):
    p=sum(r.status=="pass" for r in checks)
    f=sum(r.status=="fail" for r in checks)
    if p==4:
        return "four_pass","yes"
    if f==4:
        return "four_fail","no"
    if p and f:
        return "mixed","no"
    return "incomplete","no" if f else "undetermined"

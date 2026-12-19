"""Independent shortest path over segments with no ambiguous binary transcript.
Anchor at a row means measuring its total. Condition on the known fractions.
A pair of anchor rows is usable as adjacent anchors if and only if all feasible
segments with the same endpoint totals give the same binary transcript between
them. In one direction, fixed endpoints permit direct concatenation. In the
other direction a counterexample segment extends with the very same prefix
and suffix, because every candidate anchor considered is globally viable.
Synthetic endpoints accept every viable total. Compute the minimum number of
internal anchor rows on any path by dynamic programming.
"""
from fractions import Fraction
from pathlib import Path
import csv
base=Path(__file__).resolve().parents[1]/'inputs'/'phases.tsv'
with base.open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
def check(run,full=False):
    data=[r for r in rows if r['run']==str(run)]
    times=[int(r['time_ns']) for r in data]
    frac=[Fraction(r['q']).limit_denominator(26) for r in data]
    viable=[]
    for i,q in enumerate(frac):
        # 2W+1 = 2 q (N+1), integer and odd. Determine N from reduced fraction q.
        D=q.denominator//2
        assert q.denominator==2*D and q.numerator%2==1
        candidates=range(D-1,13,2*D)
        viable.append({n:n-(q.numerator*((n+1)//D)-1)//2 for n in candidates})
        assert all(0<=p<=n for n,p in viable[-1].items())
    # Exact chain consistency by arc pruning until done.
    def prune(dom):
        change=True
        while change:
            change=False
            for i,j in [(i,i+1) for i in range(len(dom)-1)]+[(i,i-1) for i in range(len(dom)-1,0,-1)]:
                a={x for x in dom[i] if min(abs(x-y) for y in dom[j])<=3*abs(times[i]-times[j])}
                assert a
                if len(a)<len(dom[i]):change=True
                dom[i]=a
        return dom
    legal=prune([set(d) for d in viable])
    def unresolved(sets):
        return sum(len({viable[i][x]>0 for x in row})>1 for i,row in enumerate(sets))
    m=len(legal)
    def furthest(s):
        # range of accessible transcripts at each destination and source anchor
        paths={(x,x):(0,0) for x in legal[s]} if s>=0 else {(None,None):(0,0)}
        for t in range(s+1,m+1):
            cand={}
            for (origin,cur),(low,high) in paths.items():
                for nxt in (legal[t] if t<m else [None]):
                    if cur is not None and nxt is not None and abs(nxt-cur)>3*(times[t]-times[t-1]):continue
                    key=(origin,nxt)
                    digit=0 if nxt is None else nxt if full else int(viable[t][nxt]>0)
                    values=16*low+digit,16*high+digit
                    if key in cand:
                        u,v=cand[key]
                        cand[key]=min(u,values[0]),max(v,values[1])
                    else:cand[key]=values
            paths=cand
            if any(u!=v for u,v in paths.values()):
                # This segment fails, so any extension also fails.
                return t-1
        return m
    dist={m:0}
    chosen={}
    compatible={}
    number={m:1}
    for s in range(m-1,-2,-1):
        f=furthest(s)
        edges=list(range(s+1,f+1))
        best=min(dist[e] for e in edges)
        dist[s]=1+best
        compatible[s]=[e for e in edges if dist[e]==best]
        chosen[s]=max(compatible[s])
        number[s]=sum(number[e] for e in edges if dist[e]==best)
    picked=[]
    z=-1
    while chosen[z]!=m:
        z=chosen[z]
        picked.append(z)
    assert len(picked)==dist[-1]-1
    # Only now consult the actual archived totals.
    truth=[int(r['protein'])+int(r['water']) for r in data]
    feasible=prune([set(d) if i not in picked else {truth[i]} for i,d in enumerate(legal)])
    assert not unresolved(feasible)
    assert all(truth[i] in d and viable[i][truth[i]]==int(data[i]['protein']) for i,d in enumerate(feasible))
    # For every shortest schedule, determine how many unresolved count pairs
    # remain after supplying the actual anchor values. A segment cost depends
    # only on its immediate endpoints when their actual totals are revealed.
    from functools import lru_cache
    @lru_cache(None)
    def residual_bound(left):
        if left==m:return 0,0
        decisions=[]
        for right in compatible[left]:
            start=max(left,0)
            stop=min(right+1,m)
            segment=[set(legal[i]) if i not in (left,right) else {truth[i]} for i in range(start,stop)]
            for j in range(1,len(segment)):
                i=start+j
                segment[j]={x for x in segment[j] if any(abs(x-y)<=3*(times[i]-times[i-1]) for y in segment[j-1])}
            for j in reversed(range(len(segment)-1)):
                i=start+j
                segment[j]={x for x in segment[j] if any(abs(x-y)<=3*(times[i+1]-times[i]) for y in segment[j+1])}
            assert all(d for d in segment)
            cost=sum(len(d)>1 for d in segment)
            lo,hi=residual_bound(right)
            decisions.append((lo+cost,hi+cost))
        return min(r[0] for r in decisions), max(r[1] for r in decisions)
    counts=len(picked),unresolved(legal),sum(len(s)>1 for s in feasible)
    print(run, 'residuals over all optimal schedules', residual_bound(-1))
    print(run, 'all counts' if full else 'presence', counts,
          'optimal fixed schedules',number[-1],'remaining ambiguous timestamps',
          [times[i] for i,s in enumerate(feasible) if len(s)>1])
    return counts
a,b=check(5),check(35)
assert (a[0],b[0])==(23,83) and a[1]+b[1]==150 and a[2]+b[2]==26
assert check(5,True)[0]==32 and check(35,True)[0]==99

"""Reproduce the masked-data and precision audits with Python 3.10+."""
from pathlib import Path
from collections import Counter, defaultdict
import csv, hashlib, math
from itertools import combinations, product
from fractions import Fraction as F

here = Path(__file__).resolve().parent

def read(name, digest):
    path = here / name
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    with path.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

def write(name, columns, values):
    with (here / name).open('w') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(values)

def q(w,p):
    return F(2*w+1,2*(w+p+1))

def decode(x,z):
    # Recover only the neighborhood reading. No time, label or oxygen counts.
    return math.sin(x/(1-z))**2

def oddpart(n):
    m = n + 1
    while m%2==0:
        m //= 2
    return m

def pairs(cap):
    return [(w,n-w) for n in range(cap+1) for w in range(n+1)]

def codes(name,n):
    return {'angle':0, 'total':n, 'bands':n//2, 'odd':oddpart(n)}[name]

def compatible(states, observed, code, symbol, error):
    return [(w,p) for w,p,y in states if abs(y-observed)<=error+1e-9 and codes(code,w+p)==symbol]

def count_report(obs):
    readings = []
    counts = Counter()
    for r in obs:
        x,y,z = (float(r['dne_'+k]) for k in 'xyz')
        assert abs(x*x+y*y+z*z-1)<1e-9
        f = decode(x,z)
        w,p = int(r['water']),int(r['protein'])
        assert abs(f-float(q(w,p)))<1e-9
        counts[q(w,p),w,p] += 1
        readings.append((int(r['run']),f,w,p))
    assert len(readings)==1000 and max(w+p for _,_,w,p in readings)==6
    write('observed.csv','smoothed_water_fraction W P checkpoints',
          [(f,w,p,c) for (f,w,p),c in sorted(counts.items())])
    output = []
    for cap in (8,12,16,24):
        states = [(w,p,float(q(w,p))) for w,p in pairs(cap)]
        for err,code in product((0,.01,.05),('angle','total','bands','odd')):
            groups = defaultdict(Counter)
            for run,f,w,p in readings:
                symbol = codes(code,w+p)
                compatible_pairs = compatible(states,f,code,symbol,err)
                ps = {j for _,j in compatible_pairs}
                for g in (run,'combined'):
                    v = groups[g]
                    v['N'] += 1
                    v['empty'] += not ps
                    v['singleton_P'] += len(ps)==1
                    v['correct_P'] += ps=={p}
                    v['covered'] += (w,p) in compatible_pairs
                    v['ambiguous_zero'] += 0 in ps and len(ps)>1
                    v['worst_width'] = max(v['worst_width'],max(ps)-min(ps) if ps else 0)
            for g in (5,35,'combined'):
                v=groups[g]
                assert v['covered']==v['N'] and v['empty']==0
                if err==0 and code!='angle':assert v['correct_P']==v['N']
                output.append([cap,err,code,g]+[v[k] for k in keys])
    write('masked.csv','cap radius_q code run '+' '.join(keys),output)

def separation():
    # Exact rational check over all 91 pairs, not just observed counts.
    out=[]
    for code in ('angle','total','bands','odd'):
        states=pairs(12)
        possibilities=[(abs(q(*a)-q(*b)),a,b) for a,b in combinations(states,2)
                       if codes(code,sum(a))==codes(code,sum(b))]
        distance, a, b=min(possibilities)
        symbols=len({codes(code,sum(a)) for a in states})
        out.append([code,symbols,distance,distance/2,*a,*b,q(*a),q(*b)])
        assert distance=={'angle':0,'total':F(1,13),'bands':F(1,264),'odd':F(1,24)}[code]
    write('separation.csv','code symbols min_difference threshold_strict W1 P1 W2 P2 q1 q2',out)
    assert sum(q(*a)==F(1,2) for a in states)==7
    assert q(5,6)==F(11,24)
    # General odd-part formula checked over caps from 1 to 30.
    for cap in range(1,31):
        a=pairs(cap)
        g=defaultdict(list)
        for i,j in a:g[oddpart(i+j)].append(q(i,j))
        assert len(g)==cap//2+1
        distance=min(b-a for row in g.values() for a,b in zip(sorted(row),sorted(row)[1:]))
        assert distance==F(1,4*((cap+1)//2))

def bounds(mask, minimum):
    # State 0 outside the flagged interval, else age capped at the minimum.
    front={0:(0,0)}
    for item in mask:
        next_={}
        for age,(lo,hi) in front.items():
            for bit in (0,1):
                if item is not None and bit!=item: continue
                if bit==0 and 0<age<minimum:continue
                age2=min(age+1,minimum) if bit else 0
                step=int(bit==1 and age==0)
                a,b=next_.get(age2,(math.inf,-math.inf))
                next_[age2]=(min(a,lo+step),max(b,hi+step))
        front=next_
    final=[v for age,v in front.items() if age in (0,minimum)]
    if not final:return None
    return min(v[0] for v in final),max(v[1] for v in final)

def exhaustive_time():
    # Compare with all binary completions of every seven-sample mask.
    for minimum in (1,3):
        valid=[]
        for bits in product([0,1],repeat=7):
            lengths=[len(t) for t in ''.join(map(str,bits)).split('0') if t]
            if all(t>=minimum for t in lengths):valid.append((bits,len(lengths)))
        for mask in product([0,1,None],repeat=7):
            hits=[n for bits,n in valid if all(v is None or v==b for v,b in zip(mask,bits))]
            assert bounds(mask,minimum)==((min(hits),max(hits)) if hits else None)

def time_report(events):
    results=[]
    for run,end in ((5,400),(35,800)):
        flags=[0]*(end+1)
        rows=[r for r in events if int(r['run'])==run]
        for r in rows:
            t,n=int(r['loss_ns']),int(r['zero_samples'])
            assert n>=3 and t+n<=len(flags) and flags[t-1]==0
            assert (int(r['return_ns']) if r['return_ns'] else end+1)==t+n
            flags[t:t+n]=[1]*n
        assert flags[0]==0 and flags[-1]==1
        assert bounds(flags,3)==(len(rows),len(rows))
        for stride in (2,5,10):
            for offset in range(stride):
                mask=[f if i%stride==offset or i in (0,end) else None for i,f in enumerate(flags)]
                a,b=bounds(mask,1)
                c,d=bounds(mask,3)
                assert a<=c<=len(rows)<=d<=b
                results.append([run,stride,offset,len(flags)-mask.count(None),len(rows),a,b,c,d])
    write('time.csv','run stride_ns offset_ns visible_slots true_onsets low_any high_any low_3 high_3',results)

if __name__=='__main__':
    keys='N empty singleton_P correct_P covered ambiguous_zero worst_width'.split()
    obs=read('phases.tsv','3bf334c73b3c6cebf36b8aa91d0853907c2698589c13529b2d1a7cabb370d64d')
    events=read('interruptions.tsv','562e31cab52f1224aeb61720d88d87dc2f9fac71d4461f97bb19626d5096892f')
    count_report(obs)
    separation()
    exhaustive_time()
    time_report(events)
    print('Verified 1,000 checkpoints, 91 feasible pairs at cap 12, 30 odd-part caps,')
    print('4,374 exact small time masks and 34 masked event histories.')

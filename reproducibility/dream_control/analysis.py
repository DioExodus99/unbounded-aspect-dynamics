"""Published aggregate inputs and analyses. No microdata are invented."""
from pathlib import Path
from itertools import product, combinations
from hashlib import sha256
import importlib.util
import numpy as np
import pandas as pd
from scipy.stats import qmc

ROOT = Path(__file__).resolve().parents[2]
# Ableidinger et al. Table 1, during-pandemic columns, low to high.
N=10715
SURVEY=np.array([[5116,2357,1214,1097,931],[6924,1962,816,585,428]])
FIRST_ONLY=1537  # definition in Methods, count in Results
CUTS=['year','month','week','3/week']
# Dresler et al. means, waking / lucid / nonlucid. See weights.tsv header.
VCQ=np.array([[3.10,2.81,2.43,2.65,3.35,3.24],
              [3.33,1.40,3.43,2.67,3.23,3.06],
              [2.21,1.29,2.49,2.76,3.03,3.06]])
# Kussé et al. Table 3. Rows are days and columns are probe delays.
TIMES=[15,45,75,120,180]
TOTAL=np.array([[45,35,40,39,36],[41,43,39,45,46],[55,46,43,43,51]])
USABLE=np.array([[34,27,30,31,23],[36,30,28,38,34],[39,34,35,29,37]])
THEME=np.array([[2,0,2,7,2],[2,1,6,3,7],[6,2,2,1,5]])
# Table 2 first day, columns included, usable and related.
DAY1=np.array([[195,145,13],[151,107,1],[151,112,3]])
Q=[0,.25,.5,.75,1]
MULT=[.25,.5,1,2,4]


def source(file,digest):
    p=ROOT/file
    assert sha256(p.read_bytes()).hexdigest()==digest
    return p


def margins(i,j):
    assert np.all(SURVEY.sum(1)==N)
    return int(SURVEY[0,i+1:].sum()),int(SURVEY[1,j+1:].sum())


def overlap(a,b,t):
    lo,hi=max(0,a+b-N),min(a,b)
    assert 0<=lo<=hi and max(a,b)<N
    k=lo+int(t*(hi-lo))
    x,y,z=a-k,b-k,N-a-b+k
    assert min(x,y,z,k)>=0 and x+y+z+k==N
    return np.array([(a,b),(lo,hi),(k,z),(x,y),(x+y,z+k),
                     (k/a,k/b),(k,a*b/N),(x,max(0,a-b)),(y,0),
                     (x/(N-b),k/b)],dtype=float)


def survey():
    for i,j,da,db,t in product(range(4),range(4),range(-200,201,100),range(-200,201,100),Q):
        a,b=margins(i,j)
        yield (CUTS[i],CUTS[j],da,db,t),np.stack(
            [overlap(a+da+s,b+db-s,t) for s in (0,-50,50)])


def weight_grid():
    h=qmc.Halton(d=6,scramble=False).random(2000)[1:]
    assert (h>0).all()
    v=-np.log(h)
    return np.vstack([np.ones(6)/6,v/v.sum(1,keepdims=True)])


def profile(w):
    a,b,c=VCQ@w
    d=(VCQ[0]-VCQ[1])*w
    flat=np.sqrt(w)*VCQ
    unit=flat/np.linalg.norm(flat,axis=1,keepdims=True)
    def dist(arr,i,j):
        return np.linalg.norm(arr[i]-arr[j])
    return np.array([(a,b),(b,c),(a,c),(d[1],-d[2]),
                     (d[d>0].sum(),-d[d<0].sum()),
                     (abs(a-b),abs(b-c)),(dist(flat,0,1),dist(flat,1,2)),
                     (dist(unit,0,1),dist(unit,1,2)),
                     (dist(flat,0,2),dist(flat,0,1)),
                     (dist(unit,0,2),dist(unit,0,1))])


def volition():
    for i,w in enumerate(weight_grid()):
        rem=w.copy()
        rem[w.argmax()]=0
        rem/=rem.sum()
        yield (i,),np.stack([profile(v) for v in (w,(w+1/6)/2,rem)])


def time_metrics(t,u,h,pool,x,y):
    # Two columns, shorter then longer delay. Preserve the day unit for the spread.
    frac=np.array([x,y])
    assumed=h+frac*(t-u)
    avg=lambda a,b: a.sum(0)/b.sum(0) if pool else (a/b).mean(0)
    def pair(v):
        return v[1],v[0]
    adj=avg(assumed,t)
    raw=avg(h,u)
    low=avg(h,t)
    high=avg(h+t-u,t)
    day=assumed/t
    return np.array([pair(adj),pair(raw),pair(avg(u,t)),pair(low),pair(high),
                     (low[1],high[0]),(high[1],low[0]),pair(adj-raw),
                     pair(np.ptp(day,axis=0)),((day[:,1]>day[:,0]).mean(),
                                               (day[:,1]<day[:,0]).mean())])


def onset():
    for (i,j),omit,mode,x,y in product(combinations(range(5),2),range(4),['pool','day'],Q,Q):
        m=np.arange(1,4)!=omit
        mats=[v[m][:,[i,j]] for v in (TOTAL,USABLE,THEME)]
        yield (TIMES[i],TIMES[j],omit,mode,x,y),np.stack(
          [time_metrics(*mats,mode=='pool',np.clip(x-s,0,1),np.clip(y+s,0,1)) for s in (0,-.1,.1)])


def tasks():
    p=source('reproducibility/phase55_dream_continuity.py',
        '25b3a07644e216a42b185ec39235ad5d239ce9a32cc08494278dee80058d4c4e')
    spec=importlib.util.spec_from_file_location('phase55',p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert len(m.TASKS)==9
    return m.TASKS


def teams():
    result,balanced=[],[]
    rows=tasks()
    for site in ('USA','Germany','France','Netherlands'):
        v=np.array([q for loc,_,q in rows if loc==site])
        result.append(v.sum(0))
        balanced.append((v/v.sum(1,keepdims=True)).mean(0)*v.sum())
    return np.array(result),np.array(balanced)


def signals(count,x,y):
    ok,wrong,amb,silent=count/count.sum()
    known=ok+wrong
    guessed=ok+x*amb+y*silent
    return np.array([(ok,wrong),(known,amb+silent),(amb,silent),
                     (ok/known,ok),(guessed,ok),(x*amb,y*silent),
                     (guessed,1-guessed),(ok+amb+silent,ok),
                     (ok/(1-silent),ok/known),(guessed,ok/known)])


def response():
    team,bal=teams()
    for g,f,n,i,j in product(MULT,MULT,MULT,range(4),range(4)):
        v=np.array([1,g,f,n])
        yield (g,f,n,i,j),np.stack([signals(c,i/3,j/3) for c in
            (v@team,(v*[1,1,0,1])@team,v@bal)])


def inventory():
    f=source('results/dream_probe/inventory.tsv',
             'b3edf7a90c43110bc8c37ecb332846b8774c7aa0325ca9cceebc648bd73baf74')
    d=pd.read_csv(f,sep='\t')
    assert len(d)==380 and d.report.notna().sum()==369
    for stage,key in [(0,'FR-W'),(1,'FR-N1'),(2,'FR-N2'),(5,'FI-REM')]:
        x=d[d.stage==stage]
        assert x.study.eq('turku' if stage==5 else 'oudiette').all()
        obs=x.dropna(subset=['report'])
        counts=pd.crosstab(obs.person,obs.report).reindex(columns=[0,1,2],fill_value=0).values
        freq=counts.sum(0)/counts.sum()
        pp=(counts/counts.sum(1,keepdims=True)).mean(0)
        yield key,len(x)-len(obs),len(counts),counts.sum(0),freq,pp


def latent(p,u,v,c):
    e=p[2]+p[1]*u+p[0]*v
    e=min(1.,float(e))
    lo,hi=max(0.,e+c-1),min(e,c)
    return np.array([(e,c),(lo,hi),(e-hi,e-lo),(c-hi,c-lo),
                     (1-e-c+lo,1-e-c+hi),
                     (e*c,lo),(hi,e*c),(e+c-2*hi,e+c-2*lo),
                     (e-hi,c-hi),(e,p[1]+p[2])])


def absence():
    for name,missing,n,counts,freq,pp in inventory():
        for (mode,p),u,v,j in product([('reports',freq),('people',pp)],Q,Q,range(1,20,2)):
            yield (name,mode,u,v,j/20),np.stack([latent(p,u,v,(j+s)/20) for s in (0,-1,1)])

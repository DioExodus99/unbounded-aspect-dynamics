"""Independent calculation from the written plan. No calls to the scoring functions."""
import csv
import gzip
import json
import math
import sys
from collections import Counter
from itertools import combinations, product, permutations
from functools import lru_cache
from pathlib import Path
import numpy as np
from layout import audit

def readtab(path):
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt") as f:
        return list(csv.DictReader(f,delimiter="\t"))


def delivery(a,r,d,g):
    # Convolution on each stream, then sum quarter-bin samples.
    def stream(code):
        s=np.zeros(6)
        s[1],s[4]=[a if ch=="H" else -a for ch in code]
        v=np.convolve(s,(1-r)*r**np.arange(240))
        assert abs(v.sum()-s.sum())<1e-12
        w=np.r_[np.zeros(round(d*4)),np.repeat(v,4)]
        return (1+w[:24]).reshape(2,12).sum(axis=1)/4
    h,l,k=map(stream,["HL","LH","HH"])
    a1=h+g*h
    b2=l-g*l
    return [(sum(a1),sum(b2)),(a1[0]-b2[0],2*a),
            (k[0]+k[0]*g,h[0]-h[0]*g),(k[1]+k[1]*g,l[1]-l[1]*g),
            (h[0]-l[0]-g*(h[0]+l[0]),a1[0]-b2[0])]


def choice(b,c,h,q,order):
    def p(delta):
        estimates = [math.exp(delta+x)/(1+math.exp(delta+x)) for x in (q,-q)]
        return sum(estimates)/2 if order==0 else estimates[order-1]
    return [(p(b-c),.5),((p(b+h)+p(b-h))/2,.5),((p(c+h)+p(c-h))/2,.5),
            (p(b+h),p(b-h)),(p(b+c),p(b-c))]


def missing(p,s,m,kind):
    # Exact counts in two hypothetical lists of 40,000 each.
    w=np.array([round(40000*(p+s)),round(40000*(p-s))])
    t=np.stack([w,40000-w],axis=1)
    obs=t.copy()
    for order,answer in product(range(2),repeat=2):
        if kind in (["HL","LH"][answer],"first" if order==answer else "second"):
            obs[order,answer]-=round(t[order,answer]*m)
    counts=obs.sum(axis=1)
    return [(obs[:,0].sum()/obs.sum(),p),((obs[:,0]/counts).mean(),p),
            (obs[:,0].sum()/80000,.5),((obs[:,0].sum()+80000-obs.sum())/80000,.5),
            ((40000-counts[0])/40000,(40000-counts[1])/40000)]


@lru_cache(None)
def distribution(n,k,r,p):
    # Adjacent-mass ratios, then polynomial multiplication by binary powers.
    mass=[1.]
    for j in range(k):
        ratio=(k-j)/(j+1)
        if r==0:
            ratio*=p/(1-p)
        else:
            ratio*=(p*(1-r)+r*j)/((1-p)*(1-r)+r*(k-j-1))
        mass.append(mass[-1]*ratio)
    base=np.array(mass)/sum(mass)
    z=np.ones(1)
    count=n
    while count:
        if count%2:
            z=np.polynomial.polynomial.polymul(z,base)
        count//=2
        if count:
            base=np.polynomial.polynomial.polymul(base,base)
    assert abs(z.sum()-1)<1e-10
    var=z @ ((np.arange(n*k+1)-n*k*p)**2)
    assert abs(var-n*k*p*(1-p)*(1+(k-1)*r))<1e-7
    return z


@lru_cache(None)
def lower(n,k,r):
    z=distribution(n,k,r,.5)
    acc=0
    for j,prob in enumerate(z):
        acc+=prob
        if acc>.025:
            return j-1


def tail(n,k,r,p,assumed=None):
    last=lower(n,k,r if assumed is None else assumed)
    z=distribution(n,k,r,p)
    return sum(z[:last+1]),sum(z[n*k-last:])


def repeats(n,k,r,p):
    lo,hi=tail(n,k,r,p)
    power=lo+hi
    return [(power,sum(tail(n,k,r,.5))),(power,sum(tail(n,k,r,p,0))),
            (power,sum(tail(n,1,0,p))),(hi,lo),(power,.8)]


def grids():
    yield product([.1,.2,.3,.4,.5],[0,.2,.4,.6,.8],[0,.25,.5,.75,1],[0,.01,.02,.05])
    yield product(range(-2,3),range(-2,3),[-1,-.5,0,.5,1],[0,.5,1,2])
    yield product([.5,.52,.55,.6,.65],[0,.025,.05,.075,.10],[.02,.05,.1,.15,.2],["HL","LH","first","second"])
    yield product([12,24,36,48,72],[2,4,6,8],[0,.05,.15,.30,.5],[.52,.55,.60,.65,.70])


def family(i,a,b,c,d):
    if i==0:
        return [delivery(a,b,c,y) for y in (d,d/2,2*d)]
    if i==1:
        return [choice(a,b,c,d,order) for order in range(3)]
    if i==2:
        return [missing(a,b,y,d) for y in (c,c/2,c*2)]
    return [repeats(a,b,y,d) for y in (c,c/2,.25+c/2)]


def check(base):
    dest=base/"results/taste_branches/correction"
    rows=[]
    for i,(name,grid) in enumerate(zip(["delivery","choice","missing","repeats"],grids())):
        data=readtab(dest/(name+".tsv.gz"))
        assert len(data)==2500
        for j,args in enumerate(grid):
            main,u,v=family(i,*args)
            subset=data[5*j:5*j+5]
            assert len({r["question"].split()[0] for r in subset})==5
            for z,r in enumerate(subset):
                assert tuple(json.loads(r["setting"]))==args
                a,b=main[z]
                c=u[z][0]-u[z][1]
                d=v[z][0]-v[z][1]
                got=np.array([float(r[x]) for x in ["A","B","difference","check3","check4"]])
                np.testing.assert_allclose(got,[a,b,a-b,c,d],rtol=0,atol=1e-10)
                x,y,w=[float(r[k]) for k in ("sx","sy","sz")]
                np.testing.assert_allclose([x/(1-w),y/(1-w),x*x+y*y+w*w],[a,b,1],rtol=0,atol=1e-10)
                assert int(r["root"])==int(subset[0]["phase"]) and int(r["parent"])<int(r["phase"])
                if z:
                    assert int(r["parent"])>=int(r["root"])
            if i==2:
                assert main[2][0]-1e-12<=args[0]<=main[3][0]+1e-12
        rows+=data
    assert len(set(r["question"] for r in rows))==10000
    assert [int(r["phase"]) for r in rows]==list(range(95205,105205))
    for i in range(0,10000,250):
        start=95205+i
        page=base/"phases"/f"{start:06}-{start+249:06}.md"
        lines=page.read_text().splitlines()[-250:]
        for r,l in zip(rows[i:i+250],lines):
            assert l.startswith("| "+r["phase"]+" | "+r["question"]+" |")
            assert all(format(float(r[v]),".5f") in l for v in ["A","B","difference","check3","check4"])
    summary=readtab(dest/"thresholds.tsv")
    assert len(summary)==100
    for x in summary:
        n,k,r=int(x["N"]),int(x["k"]),float(x["correlation"])
        assert int(x["largest_low"])==lower(n,k,r)
        assert int(x["smallest_high"])==n*k-lower(n,k,r)
        for t,field in [(r,"null_size"),(0,"naive_null_size")]:
            assert abs(sum(tail(n,k,r,.5,t))-float(x[field]))<1e-10
        assert float(x["null_size"])<=.05+1e-10
    audit(readtab(dest/"mock_layout.tsv"))
    g=json.loads((dest/"sphere.json").read_text())
    assert len(g["determinants"])==15
    assert len(g["axes"])==6
    t=np.array([a["terms"] for a in g["axes"]])
    assert np.linalg.matrix_rank(t[:2])==2 and np.linalg.matrix_rank(t[:3])==3
    assert sum(np.linalg.matrix_rank(t[[i,j],:2])==2 for i,j in combinations(range(6),2))==13
    for pair,other,flat,projected in g["determinants"]:
        assert np.sign(flat)==np.sign(projected)
    orders=(dest/"word_orders.txt").read_text().splitlines()
    assert len(orders)==24 and all(Counter(q.split())==Counter("can sampling change taste".split()) for q in orders)
    assert len(set(orders))==24
    print("Verified 10,000 rows, 40,000 check values, sphere recovery, 40 pages and 100 thresholds.")


if __name__=="__main__":
    check(Path(sys.argv[1]))

"""One model per branch. Each result is ten pairs, with native scales in questions.py."""
from functools import lru_cache
import csv
import numpy as np
from scipy.special import expit
from scipy.stats import binom
from inputs import ROOT, sample


def events(z,t,f):
    a,l,b,m=(z>=t-1e-11).astype(float).T
    x,y=b-a,m-l
    if f==0:
        return [(b,a),(b*a,(1-b)*(1-a)),(abs(x),1-abs(x)),(m,l),
                (a,l),(b,m),(x*y>0,x*y<0),(abs(x)*(1-abs(y)),abs(y)*(1-abs(x))),
                (a*(1-l),b*(1-m)),(l*(1-a),m*(1-b))]
    return [(a*b,a*(1-b)),((1-a)*b,(1-a)*(1-b)),(abs(x),abs(y)),
            (a*l,b*m),(a*(1-l),b*(1-m)),((1-a)*l,(1-b)*m),
            ((x==0)&(y==0),(x!=0)&(y!=0)),(x*y>0,x*y<0),
            (a*(1-l)*(1-b)*m,(1-a)*l*b*(1-m)),(a*b*(1-l)*(1-m),(1-a)*(1-b)*l*m)]


def forecasts(z,t,h):
    train=z[:,:2]
    target=(z[:,2]>=t-1e-11).astype(float)
    old=(z[:,0]>=t-1e-11).astype(float)
    base=(target.sum()-target+1)/(len(target)+1)
    den=1+(train**2).sum(axis=1)
    coords=np.column_stack([2*train,den-2])/den[:,None]
    dist=lambda x: ((x[:,None,:]-x[None,:,:])**2).sum(axis=-1)
    def fit(d):
        w=np.exp(-d/(2*h*h))
        np.fill_diagonal(w,0.)
        return (w@target+2*base)/(w.sum(axis=1)+2)
    raw=fit(dist(train))
    chord=dist(coords)/4
    sph=fit(chord)
    corrected=fit(chord*np.outer(den,den))
    assert np.max(abs(corrected-raw))<1e-11
    return target,base,old,raw,sph,corrected


def forecast_metrics(z,t,h):
    y,b,o,r,s,c=forecasts(z,t,h)
    loss=lambda v: np.mean((v-y)**2)
    return [(loss(r),loss(s)),(loss(r),loss(b)),(loss(s),loss(b)),(loss(o),loss(s)),
            (loss(c),loss(r)),(r.mean(),y.mean()),(s.mean(),y.mean()),
            (np.mean(abs(r-s)),np.mean(abs(r-b))),
            (np.mean(abs(s-y)),np.mean(abs(r-y))),
            (np.mean((r>=.5)==y),np.mean((s>=.5)==y))]


def pulse(a,s,comp=True):
    q=s*s if comp else 0
    return a*np.array([1.,-1.,-q,q,0,0,0,0])


def filt(x,r):
    last=0.
    result=[]
    for a in x:
        last=r*last+(1-r)*a
        result.append(last)
    return np.array(result)


def delivery(a,s,r,lag,stages):
    def metrics(comp):
        raw=pulse(a,s,comp)
        x=raw.copy()
        for _ in range(stages):
            x=filt(x,r)
        w=(1-lag)*x+lag*np.r_[0,x[:-1]]
        return [x[3],w[0],abs(x[3]),w[:4].sum(),sum(abs(w[4:])),max(w),min(w),
                np.dot(w,w),abs(w[3]),abs(w[7])]
    c,b=metrics(True),metrics(False)
    return list(zip(c,b))


def sensor(shape,a,r,v,k):
    u=pulse(a,.5,shape=="compensated")
    o=filt(u,r)
    d=filt(o/(1+k*abs(o)),v)
    return [(o[0],d[0]),(o[3],d[3]),(max(o),max(d)),(min(o),min(d)),
            (o[:4].sum(),d[:4].sum()),(abs(o[4:]).sum(),abs(d[4:]).sum()),
            (o@o,d@d),(np.mean(abs(o-u)),np.mean(abs(d-u))),
            (o[0]-o[1],d[0]-d[1]),(np.mean(abs(d-o)),np.mean(abs(d-filt(o,v))))]


def recall(p,r,w,q,rule):
    kept=.5+(p-.5)*r
    cue=q if rule=="same" else 1-q
    steady=(1-w)*kept+w*.5
    agree=(1-w)*kept+w*cue
    conflict=(1-w)*kept+w*(1-cue)
    neutral=(1-w)*.5+w*cue
    return [(p,kept),(agree,conflict),(steady,p),(neutral,.5),(agree,kept),
            (conflict,.5),(w*cue,(1-w)*kept),(abs(steady-.5),abs(neutral-.5)),
            (p*(1-conflict),(1-p)*conflict),(steady,(agree+conflict)/2)]


def assay(p,b,c,m,side):
    sham=p+b
    active=sham+c
    yes=active*(1-m if side=="yes" else 1)
    no=(1-active)*(1-m if side=="no" else 1)
    obs=yes/(yes+no)
    return [(sham,p),(active,sham),(obs,active),(obs,sham),(obs,p),
            (active-yes,1-active-no),(yes,1-no),(yes,sham),(1-no,sham),
            (abs(obs-active),abs(c))]


def mixtures(u,v,w,k,mode):
    p=w*u+(1-w)*v
    def avg(fn):
        return w*fn(u)+(1-w)*fn(v) if mode=="stable" else fn(p)
    up=lambda x: x**k
    down=lambda x: (1-x)**k
    split=lambda x: 2*(k-1)*x*(1-x)
    majority=lambda x: binom.sf(k//2,k,x)
    tie=lambda x: binom.pmf(k//2,k,x)
    return [(avg(up),up(p)),(avg(down),down(p)),(avg(split),split(p)),
            (avg(majority),majority(p)),(avg(tie),tie(p)),
            (avg(lambda x:x*(1-x)/k+(x-p)**2),p*(1-p)/k),
            (avg(up)/avg(lambda x:x**(k-1)),avg(lambda x:x*(1-x)**(k-1))/avg(lambda x:(1-x)**(k-1))),
            (1-avg(up)-avg(down),1-up(p)-down(p)),
            (avg(lambda x:x**k),avg(lambda x:(1-x)**k)),
            (avg(lambda x:k*x**(k-1)*(1-x)),k*p**(k-1)*(1-p))]


@lru_cache(None)
def template():
    path=ROOT/"results/taste_branches/correction/mock_layout.tsv"
    slots="mirror both start_H start_L finish_H finish_L identical positive".split()
    high={"HH":1,"HL":1,"LH":-1,"LL":-1,"Ref":0,"P+":1,"P-":-1}
    level={"HH":1,"HL":0,"LH":0,"LL":-1,"Ref":0,"P+":1,"P-":-1}
    z=[]
    last=0
    with path.open() as h:
        for row in csv.DictReader(h,delimiter="\t"):
            a,b=row["A"],row["B"]
            slot=int(row["slot"])
            order=1 if row["first"]=="A" else -1
            if slot==1:
                last=0
            z.append([slot,slots.index(row["comparison"]),(high[a]-high[b])/2,
                      order,1 if row["A_line"]=="1" else -1,order*last])
            last=level[b if order==1 else a]
    return np.array(z).T


def order(b,q,c,n,g):
    pos,j,x,o,line,h=template()
    good=pos<=n
    p=expit(b*x+q*o+g*line-c*h)
    rates=lambda mask: np.bincount(j[mask].astype(int),p[mask],minlength=8)/np.bincount(j[mask].astype(int),minlength=8)
    small,full=rates(good),rates(pos<=8)
    m=good&(j==0)
    return list(zip(small,full))+[(p[m&(o>0)].mean(),p[m&(o<0)].mean()),
                                 (p[m&(line>0)].mean(),p[m&(line<0)].mean())]


@lru_cache(None)
def cuts(n,d):
    x=np.arange(n+1)
    primary=binom.sf(x-1,n,.5)<=.025
    lower=binom.sf(x-1,n,.5-d)<=.05
    upper=binom.cdf(x,n,.5+d)<=.05
    return primary,lower,upper,(~primary)&(~primary[::-1])


@lru_cache(None)
def law(n,p):
    return binom.pmf(np.arange(n+1),n,p)


def decision(n,p,q,d,e):
    positive,lo,hi,ns=cuts(n,d)
    truth=law(n,p)
    test=law(n,p+e*(1-2*p))
    control=law(n,q+e*(1-2*q))
    a=test@positive
    b=control@(lo&hi)
    c=control@ns
    return [(a,truth@positive),(b,c),(control@lo,control@hi),(a,b),
            (a*b,a*c),(max(0,a+b-1),min(a,b)),(a*b,.8),
            (control@(ns&~(lo&hi)),control@(~ns&lo&hi)),
            (b,law(n,.5)@(lo&hi)),(test@positive[::-1],a)]


def compute(f,args,data):
    if f in (0,1,8):
        z,t=sample(data,f,args)
        if len(z)<3:
            raise ValueError("No gate for this branch")
        if f==8:
            values=np.array([forecast_metrics(z,t,h) for h in (.25,.125,.5)])
        else:
            x=np.asarray(events(z,t,f),dtype=float)
            d=x[:,0]-x[:,1]
            drops=(d.sum(axis=1)[:,None]-d)/(len(z)-1)
            return np.column_stack([x.mean(axis=2),drops.min(axis=1),drops.max(axis=1)]),len(z)
    else:
        fn=[None,None,delivery,sensor,recall,assay,mixtures,order,None,decision][f]
        k={2:2,3:3,4:1,5:3,6:2,7:3,9:0}[f]
        step={2:.05,3:.05,4:.1,5:0,6:.1,7:1,9:0}[f]
        v=args[k]
        changes=[v-step,v+step] if step else [(v//2 if f==9 else v/2),v*2]
        values=np.array([fn(*args[:k],x,*args[k+1:]) for x in [v]+changes])
    return np.column_stack([values[0],values[1,:,0]-values[1,:,1],values[2,:,0]-values[2,:,1]]),len(z) if f==8 else 0

"""Second implementations of every numerical row, independent of models.py."""
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from itertools import product
import hashlib
import csv
import gzip
import json
import sys
import numpy as np
import openpyxl
from scipy.spatial.distance import cdist
from scipy.special import comb
from inputs import NAMES, GRID, OUT, START, PANELS, VALID, ATTR
from questions import ITEMS, ORIGINS


def read(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=="446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3"
    w=openpyxl.load_workbook(path,data_only=True,read_only=True)
    data=defaultdict(list)
    for panel in PANELS:
        rec=defaultdict(list)
        for _,person,recipe,time,word,value,*unused in w[panel].values:
            if recipe in VALID:
                rec[person,recipe].append((time,word,value))
        for (p,s),events in sorted(rec.items()):
            end=events[-1][0]
            assert end>0 and events[-1][1]=="STOP" and events[0][0]==0
            lengths=np.arange(1,11)*end/30
            active=set()
            dwell=np.zeros((5,10,2))
            for (a,label,v),(b,*_) in zip(events,events[1:]):
                assert 0<=a<=b
                if panel=="TDS":
                    active.clear()
                if v:
                    active.add(label)
                else:
                    active.discard(label)
                for word in active:
                    if word in ATTR[:5]:
                        i=ATTR.index(word)
                        dwell[i,:,0]+=np.clip(lengths-a,0,b-a)
                        dwell[i,:,1]+=np.clip(b-end+lengths,0,b-a)
            for j,word in enumerate(ATTR[:5]):
                data[panel,s,word].append(dwell[j]/lengths[:,None])
    w.close()
    return {k:np.array(v) for k,v in data.items()}


def report(data,f,args):
    if f==0:
        task,word,width,cut=args
        a,b="S12","S13"
    else:
        a,task,word,width,cut=args
        b=a+"_2"
    x,y=[data[task,s,word][:,width-1,:] for s in (a,b)]
    assert len(x)==len(y)==50
    return x,y,cut/10


def comparisons(x,y,t,f):
    # Count people with each of 16 possible binary response patterns.
    a,b=(x>=t-1e-11).astype(int).T
    c,d=(y>=t-1e-11).astype(int).T
    counts=np.bincount(8*a+4*b+2*c+d,minlength=16)
    table=[]
    for u,v,r,s in product(range(2),repeat=4):
        old=2*u+v
        new=2*r+s
        if f==0:
            line=[(r,u),(u+r==2,u+r==0),(r!=u,r==u),(s,v),(u,v),(r,s),
                  ((old,new) in [(0,3),(3,0)],(old,new) in [(1,2),(2,1)]),
                  (u!=r and v==s,u==r and v!=s),(old==2,new==2),(old==1,new==1)]
        else:
            line=[(u and r,u and not r),(not u and r,not u and not r),(u!=r,v!=s),
                  (old==3,new==3),(old==2,new==2),(old==1,new==1),(old==new,old+new==3),
                  ((old,new) in [(0,3),(3,0)],(old,new) in [(1,2),(2,1)]),
                  ((old,new)==(2,1),(old,new)==(1,2)),(old==new==2,old==new==1)]
        table.append(line)
    M=np.array(table,dtype=float)
    total=np.einsum("i,ijk->jk",counts,M)
    drops=((total-M[counts>0])/49)
    delta=drops[:,:,0]-drops[:,:,1]
    return np.column_stack([total/50,delta.min(axis=0),delta.max(axis=0)])


def kernels(x,y,t,h):
    z=(y[:,0]>=t-1e-11).astype(float)
    base=(sum(z)-z+1)/51
    dist=cdist(x,x,"sqeuclidean")
    den=1+np.linalg.norm(x,axis=1)**2
    def smooth(metric):
        w=np.exp(-metric/(2*h*h))
        # Remove the diagonal contribution without changing the weights of peers.
        return (np.sum(w*z,axis=1)-z+2*base)/(np.sum(w,axis=1)+1)
    r=smooth(dist)
    s=smooth(dist/np.outer(den,den))
    mse=lambda v:np.linalg.norm(z-v)**2/50
    return [(mse(r),mse(s)),(mse(r),mse(base)),(mse(s),mse(base)),(mse(x[:,0]>=t-1e-11),mse(s)),
            (mse(r),mse(r)),(sum(r)/50,sum(z)/50),(sum(s)/50,sum(z)/50),
            (np.linalg.norm(s-r,1)/50,np.linalg.norm(r-base,1)/50),
            (np.linalg.norm(z-s,1)/50,np.linalg.norm(z-r,1)/50),
            (1-mse(r>=.5),1-mse(s>=.5))]


def kernel(r):
    return (1-r)*r**np.arange(8)


def path(a,s,r,d,m):
    def evaluate(w):
        v=a*np.array([1,-1,-w*w,w*w])
        impulse=kernel(r)
        if m==2:
            impulse=np.convolve(impulse,impulse)
        out=np.convolve(v,impulse)[:8]
        z=np.convolve(out,[1-d,d])[:8]
        return out[3],z[0],abs(out[3]),sum(z[:4]),sum(map(abs,z[4:])),max(z),min(z),sum(z*z),abs(z[3]),abs(z[-1])
    return np.array([evaluate(s),evaluate(0)]).T


def readout(shape,a,r,v,k):
    b=0 if shape=="simple" else a/4
    raw=np.array([a,-a,-b,b,0,0,0,0])
    u=np.convolve(raw,kernel(r))[:8]
    y=np.convolve(np.sign(u)*abs(u)/(1+k*abs(u)),kernel(v))[:8]
    desc=lambda x:[x[0],x[3],max(x),min(x),sum(x[:4]),sum(abs(x[4:])),sum(x**2),sum(abs(raw-x))/8,x[0]-x[1]]
    z=np.convolve(raw,np.convolve(kernel(r),kernel(v)))[:8]
    return np.array([desc(u)+[sum(abs(y-u))/8],desc(y)+[sum(abs(y-z))/8]]).T


def memory(p,r,w,q,m):
    retain=r*p+.5*(1-r)
    z=q if m=="same" else 1-q
    probs=[retain+w*(j-retain) for j in [z,1-z,.5]]
    a,b,d=probs
    e=.5+w*(z-.5)
    return [(p,retain),(a,b),(d,p),(e,.5),(a,retain),(b,.5),
            (w*z,(1-w)*retain),(abs(d-.5),abs(e-.5)),(p-p*b,b-p*b),(d,(a+b)*.5)]


def sampling(p,b,c,m,side):
    # 40,000 hypothetical mass units. Integer responses verify extreme completions.
    sham=p+b
    active=sham+c
    yes=round(active*40000)
    no=40000-yes
    dropped=[0,0]
    dropped[side=="no"]=round((yes if side=="yes" else no)*m)
    retained=(yes-dropped[0])/(40000-sum(dropped))
    lower=(yes-dropped[0])/40000
    upper=lower+sum(dropped)/40000
    return [(sham,p),(active,sham),(retained,active),(retained,sham),(retained,p),
            (dropped[0]/40000,dropped[1]/40000),(lower,upper),(lower,sham),(upper,sham),(abs(retained-active),abs(active-sham))]


@lru_cache(None)
def strings(k):
    return np.array(list(product([0,1],repeat=k)))


def types(u,v,w,k,mode):
    bits=strings(k)
    p=w*u+(1-w)*v
    mass=lambda q:np.prod(np.where(bits,q,1-q),axis=1)
    b=mass(p)
    a=b if mode=="redrawn" else w*mass(u)+(1-w)*mass(v)
    x=bits.sum(axis=1)
    def calc(m):
        return [m[-1],m[0],m@np.sum(np.diff(bits,axis=1)!=0,axis=1),m[x>k/2].sum(),
                m[x==k/2].sum(),m@((x/k-p)**2),m[-1]/sum(m[-2:]),sum(m[1:-1]),m[-1],m[x==k-1].sum()]
    left,right=calc(a),calc(b)
    right[6]=a[1]/sum(a[:2])
    right[8]=a[0]
    return np.array([left,right]).T


@lru_cache(None)
def layout():
    # Recreate the 8 cyclic shifts and four mappings, without reading the TSV.
    hist=[0,0,0,0,0,0,0,0]
    values=[(0,0),(1,-1),(1,0),(0,-1),(1,0),(0,-1),(0,0),(1,-1)]
    for rot,ver in product(range(8),range(4)):
        last=0
        for pos,j in enumerate([0,1,7,2,6,3,5,4]):
            t=(rot+j)%8
            x=(-1)**(ver+t+pos)
            l=(-1)**(ver//2+t+rot)
            if hist[t]==0:
                hist[t]=[]
            hist[t].append((pos+1,x,l,x*last))
            last=values[t][int(x>0)]
    return np.asarray(hist).transpose(2,0,1)


def blocks(b,q,c,n,g):
    k,o,l,h=layout()
    f=(b*np.array([1,1,1,1,0,0,0,1])[:,None]+q*o+g*l-c*h)
    y=np.exp(f)/(1+np.exp(f))
    z=[(np.mean(y[j,k[j]<=n]),np.mean(y[j])) for j in range(8)]
    for t in (o,l):
        z.append(tuple(np.mean(y[0,(k[0]<=n)&(t[0]==i)]) for i in (1,-1)))
    return z


@lru_cache(None)
def bin_probs(n,p):
    x=np.arange(n+1)
    return comb(n,x)*p**x*(1-p)**(n-x)


def gates(n,p,q,d,e):
    null=bin_probs(n,.5)
    peak=np.cumsum(null[::-1])[::-1]<=.025
    inside=~(peak|peak[::-1])
    lower=np.cumsum(bin_probs(n,.5-d)[::-1])[::-1]<=.05
    upper=lower[::-1]
    joint=lower&upper
    x=bin_probs(n,p*(1-e)+(1-p)*e)
    y=bin_probs(n,q*(1-e)+(1-q)*e)
    a,b,c=x[peak].sum(),y[joint].sum(),y[inside].sum()
    return [(a,bin_probs(n,p)[peak].sum()),(b,c),(y[lower].sum(),y[upper].sum()),(a,b),
            (a*b,a*c),(max(0,a+b-1),min(a,b)),(a*b,.8),(y[inside&~joint].sum(),y[joint&~inside].sum()),
            (b,null[joint].sum()),(x[peak[::-1]].sum(),a)]


def replay(f,args,source):
    if f in (0,1,8):
        x,y,t=report(source,f,args)
        if f!=8:
            return comparisons(x,y,t,f)
        vals=[kernels(x,y,t,h) for h in (.25,.125,.5)]
    else:
        fn=[None,None,path,readout,memory,sampling,types,blocks,None,gates][f]
        i=[0,0,2,3,1,3,2,3,0,0][f]
        v=args[i]
        d=[0,0,.05,.05,.1,None,.1,1,0,None][f]
        adj=[v-d,v+d] if d else [v//2 if f==9 else v*.5,2*v]
        vals=[fn(*args[:i],u,*args[i+1:]) for u in [v]+adj]
    a,b,c=np.array(vals)
    return np.column_stack([a,b[:,0]-b[:,1],c[:,0]-c[:,1]])


def verify(path,base):
    source=read(path)
    seen=set()
    for f,name in enumerate(NAMES):
        data=[]
        for i in (1,2):
            with gzip.open(base/OUT/f"{name}_{i}.tsv.gz","rt") as stream:
                data.extend(csv.DictReader(stream,delimiter="\t"))
        assert len(data)==10000
        for j,args in enumerate(GRID[f]):
            group=data[j*10:j*10+10]
            if j%100==0:
                first=START+f*10000+j*10
                page=(base/"phases"/f"{first}-{first+999}.md").read_text().splitlines()[-1000:]
            expect=replay(f,args,source)
            actual=np.array([[float(r[k]) for k in ("A","B","check3","check4")] for r in group])
            if not np.allclose(expect,actual,rtol=0,atol=1e-10):
                raise ValueError((name,args,expect,actual))
            for i,r in enumerate(group):
                expected_id=START+f*10000+j*10+i
                assert int(r["phase"])==expected_id and r["branch"]==name
                assert int(r["parent"])==(expected_id-i if i else ORIGINS[f])
                assert tuple(json.loads(r["setting"]))==args
                assert r["question"].startswith(ITEMS[f][i][0]) and r["question"] not in seen
                seen.add(r["question"])
                x,y,z=[float(r[k]) for k in "XYZ"]
                a,b=actual[i,:2]
                assert max(abs(x/(1-z)-a),abs(y/(1-z)-b),abs(x*x+y*y+z*z-1),abs(a-b-float(r["difference"])))<1e-10
                line=page[(10*j+i)%1000]
                assert line.startswith(f'| {expected_id} | '+r["question"]+" |")
                assert all(format(float(r[t]),".5f") in line for t in ("A","B","difference"))
        print(name,"verified",flush=True)
    assert len(seen)==100000
    print("100,000 questions, 400,000 check values and 100 pages verified.")


if __name__=="__main__":
    verify(Path(sys.argv[1]),Path(sys.argv[2]))

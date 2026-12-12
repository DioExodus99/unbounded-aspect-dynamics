"""The alarm sees the paired event, never the hypothetical label or vote correctness."""
from pathlib import Path
from itertools import combinations
import numpy as np
import csv,json,hashlib,gzip
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/fault_check'
FIRST=6005205
SIZE=30000000
LAST=FIRST+SIZE-1
CHANNELS=['target','local 1','local 2','local 3','separate']
PAIRS=list(combinations(range(5),2))
MASK=[4,1,2,3,4]
DELTAS=[MASK[i]^MASK[j] for i,j in PAIRS]
MON=np.array([[.5,0],[.75,0],[.9375,0],[.75,1/64],[.75,1/16],[.75,3/16]])
WORLDS=['original','event absent','event rare','absent + false alerts','lower sensitivity',
        'uninformative alarm','wrong pair','extra false alerts','vote reversed','null']
RULES=['separate','pattern','alarm','always flip if relevant','independent','joint sphere','guarded','agreement']
COLUMNS=['joint_minus_separate','joint_minus_pattern','absent_minus_separate','rare_minus_separate',
         'absent_extra_false_minus_separate']
EPS=1.e-12
K=np.arange(8)
def write(name,header,rows):
    header=header.split() if isinstance(header,str) else header
    with (OUT/(name+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n');w.writerow(header)
        for r in rows:
            assert len(r)==len(header),(name,len(r),len(header))
            w.writerow(['NA' if x is None else f'{x:.12f}' if isinstance(x,(float,np.floating)) else x for x in r])
def block(f):
    n=FIRST+f*600000
    return f'{n:08d}-{n+599999:08d}'
def sub(b):
    n=FIRST+b*300000
    return f'{n:08d}-{n+299999:08d}'
def ledger(b):return OUT/'ledger'/(sub(b)+'.i16.gz')
def read(b):
    return np.frombuffer(gzip.decompress(ledger(b).read_bytes()),dtype='<i2').reshape(300000,len(COLUMNS))

def specs(f,i):
    i=np.asarray(i,dtype=np.int64).reshape(-1)
    assert 0<=f<50 and 0<=i.min()<=i.max()<600000
    p=(34+3*(i[:,None]//np.array([10000,1000,100,10,1])%10))/64
    s,r=MON[i//100000].T
    return p,(1+f%5)/16,s,r,DELTAS[f//5]
def base_law(p):
    # Independent enumeration of odd local and separate correctness probabilities.
    a,b,c=p[:,1:4].T
    g=np.column_stack([a*b*c+(1-a)*(1-b)*(1-c),
       (1-a)*b*c+a*(1-b)*(1-c),a*(1-b)*c+(1-a)*b*(1-c),a*b*(1-c)+(1-a)*(1-b)*c])
    h=p[:,0]*p[:,4]+(1-p[:,0])*(1-p[:,4])
    return np.concatenate([g*(1-h[:,None]),g*h[:,None]],axis=1)
def scene(base,event,rate,s,r):
    low=base*(1-rate)
    high=event*rate
    u=s[:,None];v=r[:,None]
    return np.concatenate([low*(1-v)+high*(1-u),low*v+high*u],axis=1)
def profiles(f,i):
    p,d,s,r,delta=specs(f,i)
    base=base_law(p);event=base[:,K^delta]
    # Same order of mask operations as in the sampler, including the one non-dyadic mixture.
    other=sum(base[:,K^k] for j,k in enumerate(DELTAS) if j!=f//5)/9
    nominal=scene(base,event,d,s,r)
    blind=d*s+(1-d)*r
    rev=nominal[:,np.arange(16)^4]
    q=np.stack([nominal,scene(base,event,0,s,r),scene(base,event,d/8,s,r),
        scene(base,event,0,s,r+1/16),scene(base,event,d,s/2,r),scene(base,event,d,blind,blind),
        scene(base,other,d,s,r),scene(base,event,d,s,r+1/16),rev,(nominal+rev)/2],axis=1)
    assert q.min()>=0 and abs(q.sum(2)-1).max()<EPS
    stress=scene(base,event,d/8,s/2,r+1/16)
    return q,stress
def decisions(nominal,stress,delta):
    n=len(nominal)
    x=nominal.reshape(n,2,2,4) # flag, separate wrong/right, agreement group
    z=stress.reshape(n,2,2,4)
    def choose(bad,good):
        return np.where(bad+good==0,1.,np.sign(good-bad))
    allkeep=np.ones((n,2,4))
    pat=x.sum(1);alert=x.sum(3)
    pattern=choose(pat[:,0],pat[:,1])[:,None,:]*allkeep
    alarm=choose(alert[:,:,0],alert[:,:,1])[:,:,None]*allkeep
    flip=allkeep.copy()
    if delta&4:flip[:,1]=-1
    # Product of class-conditional group and flag likelihoods times the class prior.
    marg=x.sum((1,3))
    indep=alert[:,:,:,None]*pat[:,None,:,:]*marg[:,None,::-1,None]
    naive=choose(indep[:,:,0],indep[:,:,1])
    joint=choose(np.sqrt(x[:,:,0]),np.sqrt(x[:,:,1]))
    assert np.array_equal(joint,choose(x[:,:,0],x[:,:,1]))
    guard=allkeep.copy()
    guard[:,1]=np.where((joint[:,1]<0)&(z[:,1,1]<z[:,1,0]),-1.,1.)
    agree=np.where(guard==joint,guard,0.)
    return np.stack([allkeep,pattern,alarm,flip,naive,joint,guard,agree],axis=3).reshape(n,8,8)
def metric(q,v):
    counts=q.reshape(-1,10,2,2,4)
    diff=(counts[:,:,:,1]-counts[:,:,:,0]).reshape(-1,10,8)
    total=counts.sum(3).reshape(-1,10,8)
    return diff@v,total@abs(v)
def solve(f,i):
    q,stress=profiles(f,i)
    v=decisions(q[:,0],stress,DELTAS[f//5])
    gap,c=metric(q,v)
    e=.5+.5*gap
    assert np.all(e[:,9]==.5) and np.all(e[:,0]+e[:,8]==1)
    assert np.all(e[:,0,5]>=e[:,0].max(1))
    assert np.all(e[:,1,0]>=e[:,1].max(1))
    assert np.all(e[:,3,0]>=e[:,3].max(1))
    # For non-crossing failures the separate vote is independent of the other features.
    if DELTAS[f//5]<4:assert np.all(e[:,0,5]==e[:,0,0])
    return q,v,e,c

def sampled(hist,v):
    assert np.all(hist.sum(2)==10000)
    gap,used=metric(hist.astype(float),v)
    assert np.all(abs(gap)<=used) and np.all(used<=10000)
    return 10000+gap,used
def pack(h):
    return np.column_stack([h[:,0,5]-h[:,0,0],h[:,0,5]-h[:,0,1],h[:,1,5]-h[:,1,0],
                            h[:,2,5]-h[:,2,0],h[:,3,5]-h[:,3,0]]).astype('<i2')
def classify(e,c,m):
    gain=e[:,0,m]-np.maximum(e[:,0,0],e[:,0,1])
    primary=(gain>=.01-EPS)&(c[:,0,m]>=.90-EPS)&(e[:,1,m]>=e[:,1,0]-EPS)&(e[:,2,m]>=e[:,2,0]-EPS)
    return primary,primary&(e[:,3,m]>=e[:,3,0]-EPS)
def chart(a,b):
    t=a*a+b*b
    x,y,z=2*a/(1+t),2*b/(1+t),(t-1)/(t+1)
    err=max(float(np.max(abs(x*x+y*y+z*z-1))),float(np.max(abs(x/(1-z)-a))),float(np.max(abs(y/(1-z)-b))))
    assert err<2.e-14 and np.all(np.sign(x-y)==np.sign(a-b))
    return x,y,z,err

def replay(idx,q):
    k=np.asarray(idx,dtype=np.uint64).reshape(-1,1)*50000+np.arange(1,50001,dtype=np.uint64)
    z=k*0x9e3779b97f4a7c15+0x9469f633385b7c0d
    z=(z^(z>>30))*0xbf58476d1ce4e5b9
    z=(z^(z>>27))*0x94d049bb133111eb
    u=(z^(z>>31)).astype('<u8').view('<u4').reshape(len(k),10,10000)&0x7fffffff
    cuts=np.floor(q.cumsum(2)[:,:,:-1]*(2**31)).astype('uint32')
    out=np.empty((len(k),10,16),'<u2')
    for i in range(len(k)):
        for j in range(10):
            out[i,j]=np.bincount(np.searchsorted(cuts[i,j],u[i,j],side='right'),minlength=16)
    return out

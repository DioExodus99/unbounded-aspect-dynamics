"""Independent finite probability model and eight rules. Array rows are phase indices."""
from pathlib import Path
from itertools import combinations
import numpy as np
import csv,gzip,hashlib,json

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/orientation'
FIRST=1005205
SIZE=5000000
LAST=FIRST+SIZE-1
CHANNELS=['target','local 1','local 2','local 3','separate']
PAIRS=list(combinations(range(5),2))
WORLDS=['original','no paired flip','more paired flips','lost best local','copied locals',
        'partial reversal','local reversal','weaker separate','total reversal','null']
RULES=['separate','ordinary','local majority','independent log','marginal sphere','joint','symmetric','agreement']
V=np.array([[1 if k&(1<<j) else -1 for j in range(4)] for k in range(16)],dtype=np.float64)
K=np.arange(16)
EPS=1.e-12
FIELDS=['separate_original','joint_original','joint_reversed','symmetric_original','symmetric_reversed',
        'symmetric_weak','symmetric_full_swap','symmetric_null','symmetric_coverage_original','agreement_coverage_original']
def write(name,head,rows):
    labels=head.split() if isinstance(head,str) else head
    with (OUT/(name+'.tsv')).open('w') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n')
        w.writerow(labels)
        for row in rows:
            assert len(row)==len(labels),name
            w.writerow(['NA' if x is None else f'{x:.10f}' if isinstance(x,(float,np.floating)) else x for x in row])

def block(f):
    n=FIRST+100000*f
    return f'{n:07d}-{n+99999:07d}'
def ledger(f):return OUT/'ledger'/(block(f)+'.u16.gz')
def stored(f):
    return np.frombuffer(gzip.decompress(ledger(f).read_bytes()),'<u2').reshape(100000,len(FIELDS))

def specs(f,i):
    i=np.asarray(i,dtype=np.int64).reshape(-1,1)
    assert 0<=f<50 and i.min()>=0 and i.max()<100000
    p=(34+3*(i//np.array([10000,1000,100,10,1])%10))/64
    a,b=PAIRS[f//5]
    return p,(1+f%5)/16,[15,1,2,4,8][a]^[15,1,2,4,8][b]

def profiles(f,i):
    p,d,delta=specs(f,i)
    # Marginalise the hidden target error instead of enumerating five signs as C++ does.
    ref=np.ones((len(p),16))
    for j in range(4):
        a=p[:,j+1,None]
        ref*=np.where(V[:,j]>0,a,1-a)
    base=p[:,0,None]*ref+(1-p[:,0,None])*ref[:,::-1]
    def flip(x,q=d):return (1-q)*x+q*x[:,K^delta]
    q=flip(base)
    lost=K[None,:]^(1<<np.argmax(p[:,1:4],axis=1))[:,None]
    coin=.5*(base+np.take_along_axis(base,lost,axis=1))
    copy=np.zeros_like(base)
    for k in range(16):copy[:,(k&8)+7*(k&1)]+=base[:,k]
    rev=q[:,K^7]
    allswap=q[:,::-1]
    worlds=np.stack([q,base,flip(base,d+.125),flip(coin),flip(copy),
                     .75*q+.25*rev,rev,.625*rev+.375*allswap,allswap,.5*(q+allswap)],axis=1)
    assert worlds.min()>=0 and np.all(worlds.sum(2)==1)
    return worlds

def decisions(q):
    def vote(z):return np.where(abs(z)<EPS,0,np.sign(z))
    def stack_fixed(v):return np.broadcast_to(v,(len(q),16))
    r=q@((1+V)/2)
    joint=vote(q-q[:,::-1])
    assert np.array_equal(joint,vote(np.sqrt(q)-np.sqrt(q[:,::-1])))
    rev=joint[:,K^7]
    mix=.5*(q+q[:,K^7])
    safe=vote(np.sqrt(mix)-np.sqrt(mix[:,::-1]))
    assert np.array_equal(safe,vote(mix-mix[:,::-1]))
    methods=np.stack([stack_fixed(V[:,3]),vote((2*r-1)@V.T),stack_fixed(np.sign(V[:,:3].sum(1))),
                      vote(np.log(r/(1-r))@V.T),vote((np.sqrt(r)-np.sqrt(1-r))@V.T),joint,
                      safe,np.where(joint==rev,joint,0)],axis=2)
    assert np.array_equal(-methods,methods[:,::-1])
    assert np.array_equal(safe,safe[:,K^7])
    return methods

def metrics(w,a):
    s=.5+.5*(w@a)
    c=w@np.abs(a)
    assert np.all(s[:,9]==.5) and np.all(s[:,0]+s[:,8]==1)
    assert np.all(s[:,0,6]==s[:,6,6])
    # Equal-weight Bayes score over both directions bounds any rule's worst score.
    mix=(w[:,0]+w[:,6])/2
    upper=np.maximum(mix,mix[:,::-1]).sum(1)/2
    assert np.all(s[:,0,6]==upper)
    assert np.all(s[:,0,5]>=s[:,0].max(1))
    assert np.all(upper>=np.minimum(s[:,0],s[:,6]).max(1))
    return s,c

def decode(hist,act):
    assert hist.shape[1:]==(10,16) and np.all(hist.sum(2)==10000)
    hits=10000+hist@act
    cov=hist@np.abs(act)
    assert np.all(abs(hits-10000)<=cov)
    return hits,cov

def encode(y,c):
    return np.stack([y[:,0,0],y[:,0,5],y[:,6,5],y[:,0,6],y[:,6,6],
                     y[:,7,6],y[:,8,6],y[:,9,6],c[:,0,6],c[:,0,7]],axis=1).astype('<u2')

def chart(a,b):
    t=a*a+b*b
    x,y,z=2*a/(1+t),2*b/(1+t),(t-1)/(t+1)
    err=max(float(np.max(abs(x*x+y*y+z*z-1))),float(np.max(abs(x/(1-z)-a))),float(np.max(abs(y/(1-z)-b))))
    assert err<2.e-14 and np.all(np.sign(x-y)==np.sign(a-b))
    return x,y,z,err

def passes(e,c):
    low=np.minimum(e[:,0],e[:,6])
    gain=low[:,6]-np.maximum(low[:,0],low[:,5])
    return gain,(gain>=.01-EPS)&(e[:,0,5]-e[:,0,6]<=.05+EPS)&(np.minimum(c[:,0,6],c[:,6,6])>=.90-EPS)

def sample(indices,w):
    """Independent NumPy implementation of counter addressing and joint draws."""
    k=np.asarray(indices,dtype=np.uint64).reshape(-1,1)*50000+np.arange(1,50001,dtype=np.uint64)
    z=k*0x9e3779b97f4a7c15+0x873ce8f732c94159
    z=(z^(z>>30))*0xbf58476d1ce4e5b9
    z=(z^(z>>27))*0x94d049bb133111eb
    u=(z^(z>>31)).astype('<u8').view('<u4').reshape(len(k),10,10000)&0x7fffffff
    cuts=np.floor(w.cumsum(2)[:,:,:-1]*(2**31)).astype('uint32')
    hist=np.empty((len(k),10,16),'<u2')
    for i in range(len(k)):
        for j in range(10):
            hist[i,j]=np.bincount(np.searchsorted(cuts[i,j],u[i,j],side='right'),minlength=16)
    return hist

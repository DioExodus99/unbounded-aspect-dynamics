"""Independent replay by probability mixture, exhaustive masks and indexed bytes."""
from pathlib import Path
import numpy as np,sys,hashlib,csv,json,gzip
from batch import FIRST,OUT,block
LAST=FIRST+100000000-1
ROOT=OUT.parent.parent
RULES=['Keep','Pattern','Warning','Joint','Local','Pooled','Learned joint','Learned local','Learned pooled','Agreement']
WORLDS=['Original','Clean','Rare fault','Quarter swap','Erased','Swapped','Moved fault','Improved','Hidden reversal','Null']
CELLS=['All agree','Local 1 differs','Local 2 differs','Local 3 differs']
B=np.arange(8)
MASKS=((np.arange(256)[:,None]>>B)&1)
def write(name,cols,rows):
    with (OUT/(name+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        cols=cols.split() if isinstance(cols,str) else cols
        w.writerow(cols)
        for row in rows:
            assert len(row)==len(cols),(cols,row)
            w.writerow(['NA' if x is None else f'{x:.12f}' if isinstance(x,(float,np.floating)) else x for x in row])
def ledger(n):
    a=FIRST+((n-FIRST)//500000)*500000
    return OUT/'ledger'/f'{a:09d}-{a+499999:09d}.i16.gz'
def read(file):
    return np.frombuffer(gzip.decompress(file.read_bytes()),dtype='<i2').reshape(500000,3)
def profile(n):
    if not FIRST<=n<=LAST:raise ValueError(f'Use {FIRST} to {LAST}')
    z=np.array([int(k) for k in f'{n-FIRST:08d}'])
    b=144+8*z[:4]
    p=np.r_[b,b-16*z[4:]]
    swap=np.roll(p,4)
    def mixed(m):
        m=np.array(m)
        val=p*(16-m)+(256-p)*m
        assert not np.any(val%16)
        return val//16
    initial=mixed([0,1,2,3,1,3,6,10])
    return np.stack([initial,p,mixed([0,0,0,1,0,1,2,3]),(3*p+swap)//4,(p+swap)//2,swap,
            mixed([3,2,1,0,10,6,3,1]),p+24,256-initial,np.full(8,128)])
def replay(n,p):
    counters=(n-FIRST)*16384+np.arange(80,dtype='uint64')[:,None]*168+np.arange(168,dtype='uint64')
    u=counters*0x9e3779b97f4a7c15+0xc144ae02f7c8369b
    u=(u^(u>>30))*0xbf58476d1ce4e5b9
    u=(u^(u>>27))*0x94d049bb133111eb
    x=(u^(u>>31)).astype('<u8').view('u1')
    y=x<p.reshape(80,1)
    return y[:,:1250].sum(1).reshape(10,8),y[:32,1280:].sum(1).reshape(4,8)
def pool(z,scale):
    gains=MASKS@(scale-2*z[:4]).T
    safe=np.flatnonzero((gains[:,1:]>=0).all(1))
    best=min(safe,key=lambda i:(-gains[i,0],MASKS[i].sum(),int(i)))
    return 1-2*MASKS[best]
def actions(p,q):
    def sign(condition):return np.where(condition,-1,1)
    def full(z,d):
        joint=sign(z[0]<d//2)
        guard=sign((joint<0)&(z[1:4].max(0)<=d//2))
        return [joint,guard,pool(z,d)]
    a=p[0].reshape(2,4)
    exact=full(p,256);learned=full(q,64)
    return np.stack([np.ones(8,dtype=int),np.tile(sign(a.sum(0)<256),2),
        np.repeat(sign(a.sum(1)<512),4),*exact,*learned,np.where(learned[0]==learned[1],learned[0],0)])
def score(z,d,a):
    return (8*d+(2*z-d)@a.T)
def solve(n):
    p=profile(n)
    y,q=replay(n,p)
    a=actions(p,q)
    ex=score(p,256,a);obs=score(y,1250,a)
    cover=abs(a).sum(1)
    ok=((ex[0]-max(ex[0,:2]))*100>=4096)&(cover*10>=72)&(ex[1:4]>=ex[1:4,:1]).all(0)
    stable=ok&(ex[4:8]>=ex[4:8,:1]).all(0)
    harm=((a[:,None,:]<1)&(p[None,1:4,:]>128)).any((1,2))
    flags=[ok[5],ok[4],ok[8],stable[5],stable[8],harm[5],harm[8],ok[3]]
    row=[(obs[0,5]-obs[0,0])//2,(obs[0,8]-obs[0,5])//2,sum(int(v)<<j for j,v in enumerate(flags))]
    assert np.all(ex[9]==2048) and np.all(ex[0]+ex[8]==4096)
    return dict(n=n,p=p,cal=q,y=y,a=a,e=ex,o=obs,c=cover,ok=ok,stable=stable,harm=harm,row=row)
def mark(n):
    f=ledger(n)
    return read(f)[(n-FIRST)%500000]
def sphere(a,b):
    t=a*a+b*b
    return 2*a/(1+t),2*b/(1+t),(t-1)/(t+1)

def alternative(d):
    """Exploratory fixed mask constrained in all seven known transfer environments."""
    p=d['p']
    gain=MASKS@(256-2*p[:8]).T
    safe=np.flatnonzero((gain[:,1:]>=0).all(1))
    i=min(safe,key=lambda k:(-gain[k,0],MASKS[k].sum(),int(k)))
    a=1-2*MASKS[i]
    ex=score(p,256,a)
    assert (ex[1:8]>=d['e'][1:8,0]).all()
    return i,a,ex,(ex[0]-max(d['e'][0,:2]))*100>=4096

def boundary(d):
    """Signed accuracy change on exchanging a fraction of clean flag assignments."""
    e=d['e']
    gain=(e[1,5]-e[1,0])/4096
    slope=gain-(e[5,5]-e[5,0])/4096
    limit=1. if slope<=gain else gain/slope
    assert gain>=0 and limit>=.25
    return gain,slope,limit

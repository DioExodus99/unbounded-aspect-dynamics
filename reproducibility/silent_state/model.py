"""The channels and effect sizes are hypothetical. Each row represents one five-reading case."""
import numpy as np
from itertools import combinations
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/silent_state'
FIRST=905205
LAST=1005204
CHANNEL=['local trace','distributed trace','temporal trace','open recall','directed question']
PAIRS=list(combinations(range(5),2))
WORLDS=['nominal','weaker traces','yes bias','common failure','reversed traces',
        'no recall','copied traces','weak and silent','reversed and silent','null']
RULES=['ordinary','reports','passive','independent','marginal_sphere','joint_sphere','agreement','mixture']
# Passive 0 = low, 1 = high. Answers 0 = unavailable, 1 = negative, 2 = affirmative.
SHAPE=(2,2,2,3,3)
O=np.array(list(np.ndindex(*SHAPE)))
BASIS=[np.eye(k)[O[:,i]] for i,k in enumerate(SHAPE)]
DROP=[]
for pair in PAIRS:
    o=O.copy()
    o[:,pair]=0
    DROP.append(np.eye(72)[np.ravel_multi_index(o.T,SHAPE)])
assert len(set(t.tobytes() for t in DROP))==10
EPS=1.e-12

def inputs(i):
    i=np.asarray(i).reshape(-1,1)
    assert np.all((i>=0)&(i<10000))
    return .10+.09*(i//1000),.55+.04*(i//100%10),.025+.025*(i//10%10),.05+.05*(i%10)

def distribution(f,i,w):
    a,r,g,d=inputs(i)
    if w in (1,7):g=g*.25
    if w in (4,8):g=-g
    p=np.ones((len(a),2,72))
    sign=np.array([[1.,-1.]])
    for j,m in enumerate([1.,.8,.6]):
        high=.5+sign*m*g
        if w==6 and j>0: p*=O[:,0]==O[:,j]
        else: p*=np.where(O[:,j]==1,high[:,:,None],1-high[:,:,None])
    for j in [3,4]:
        chance=a if j==3 else .1+.9*a
        if 5<=w<=8: chance=np.zeros_like(a)
        fidelity=r if j==3 else .5+.85*(r-.5)
        yes=.5+sign*(fidelity-.5)
        if w==2: yes+= (.25 if j==3 else .60)*(1-yes)
        a0=1-chance+0*sign
        p*=np.stack([a0,chance*(1-yes),chance*yes],axis=2)[:,:,O[:,j]]
    p=(1-d[:,:,None])*p+d[:,:,None]*(p@DROP[f])
    if w==3:
        p*=.6
        p[:,:,0]+=.4
    if w==9: p[:]=p.mean(axis=1,keepdims=True)
    assert p.min()>=0 and np.max(abs(p.sum(2)-1))<1.e-12
    return p

def decisions(p,q):
    # An action of +1 selects A, -1 selects B. Zero is indifference or deferral.
    def compare(x):
        s=x[:,0]-x[:,1]
        return np.where(abs(s)<=EPS,0,np.sign(s)).astype(np.int8)
    ordinary=compare(p-.5*(p*p).sum(2,keepdims=True))
    group=p.reshape(-1,2,8,9)
    reports=compare(group.sum(2))[:,np.arange(72)%9]
    passive=compare(group.sum(3))[:,np.arange(72)//9]
    log=np.zeros_like(p)
    sph=np.zeros_like(p)
    for j,b in enumerate(BASIS):
        probs=(p@b)[:,:,O[:,j]]
        log+=np.log(probs)
        sph+=np.sqrt(probs)
    joint=compare(np.sqrt(p))
    assert np.array_equal(joint,compare(np.log(p)))
    flip=compare(np.sqrt(q))
    guard=np.where(joint==flip,joint,0)
    return np.stack([ordinary,reports,passive,compare(log),compare(sph),joint,guard,compare(.5*(p+q))],axis=-1).astype('i1')

def experiment(f,i):
    p=np.stack([distribution(f,i,w) for w in range(10)],axis=1)
    np.testing.assert_allclose(p[:,5],p[:,8,::-1],rtol=0,atol=1.e-14)
    choices=decisions(p[:,0],p[:,4])
    e=p.reshape(len(p),20,72)@choices
    c=p.reshape(len(p),20,72)@abs(choices)
    e=e.reshape(len(p),10,2,8)
    c=c.reshape(len(p),10,2,8).mean(2)
    acc=.5+.25*(e[:,:,0]-e[:,:,1])
    assert abs(acc[:,5]+acc[:,8]-1).max()<1e-12
    assert c[:,5:9,6].max()<1e-12
    assert abs(acc[:,9]-.5).max()<1e-12
    return p,choices,acc,c

def criteria(acc,cov,rival=5):
    cut=acc[:,:5].min(axis=1)
    return ((cut[:,6]-cut[:,rival]>=.01-EPS)&
            (acc[:,0,6]-acc[:,0,rival]>=-.05-EPS)&(cov[:,:5,6].min(1)>=.50-EPS))

def chart(a,b):
    s=a*a+b*b
    x=2*a/(1+s)
    y=2*b/(1+s)
    z=(s-1)/(1+s)
    err=max(np.max(abs(x*x+y*y+z*z-1)),np.max(abs(x/(1-z)-a)),np.max(abs(y/(1-z)-b)))
    assert err<2.e-14 and np.max(abs((x-y)-(1-z)*(a-b)))<2.e-14
    return x,y,z,float(err)

def bounds(acc):
    v=acc[:,5,2]
    assert np.all(v>=.5-EPS)
    return np.where(v>=.60-EPS,.5+.05/np.maximum(v-.5,EPS),np.nan)

def name(f):
    return f'{FIRST+10000*f:07d}-{FIRST+10000*f+9999:07d}'

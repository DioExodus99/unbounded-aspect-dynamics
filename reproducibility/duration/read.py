"""Recreate any duration-grid experiment by ID. Needs Python 3.10+ and NumPy."""
import argparse,gzip,json,math,sys,bisect
from pathlib import Path
from fractions import Fraction
from functools import lru_cache
import numpy as np
FIRST=1152093594
root=Path(__file__).resolve().parents[2]
out=root/'results'/'duration'
envnames=['direct','mix','mix + delay','strong mix + delay','slower presentation','scale only','swapped rules','null']
sizes={15: [1660, 54738, 159560, 29135], 18: [4195, 421578, 4685752, 6109379, 530490], 21: [8922, 2221905, 67143608, 334429641, 207879948, 9420774]}
import itertools
def groups():
    start=FIRST
    for n,s in sizes.items():
        for k,r in enumerate(s,1):
            yield start,n,k,r
            start+=r
STOP=FIRST+sum(map(sum,sizes.values()))
@lru_cache(2)
def ordered(n,k):
    # Enumerate by choosing the nonzero support first.
    support=np.array(list(itertools.combinations(range(1,2*n//3),2*k)))
    pat=np.array(list(itertools.combinations(range(2*k),k)))
    state=np.ones((len(pat),2*k),dtype=np.int8)
    state[np.arange(len(pat))[:,None],pat]=-1
    arr=np.zeros((len(support),len(pat),n),dtype=np.int8)
    arr[np.arange(len(support))[:,None,None],np.arange(len(pat))[None,:,None],support[:,None,:]]=state
    v=arr.reshape(-1,n)
    change=np.diff(v,axis=1)
    stat=(change!=0).sum(1)*100+abs(change).sum(1)
    order=np.lexsort(tuple(v[:,::-1].T)+ (stat,))
    codes=stat[order];arr=v[order]
    lengths=np.searchsorted(codes,codes,side='right')-np.arange(len(arr))-1
    end=np.cumsum(lengths)
    assert end[-1]==sizes[n][k-1]
    return arr,end
def locate(pid):
    if not FIRST<=pid<STOP:raise ValueError('outside fixed list')
    start,n,k,_=max(x for x in groups() if x[0]<=pid)
    v,end=ordered(n,k)
    i=int(np.searchsorted(end,pid-start,side='right'));j=i+1+pid-start-(int(end[i-1]) if i else 0)
    return n,k,i,j
def word(n,k,rank):
    return ordered(n,k)[0][rank].tolist()
def iround(v):return int(abs(v)+.5)*(1 if v>0 else -1)
def evidence(A,B):
    delta=[a-b for a,b in zip(A,B)]
    n=len(A);m=n//3;Q=2**24;result=[]
    for r,d in [(0,0),(.5**(12/n),0),(.5**(12/n),n/12),(.75**(12/n),n/12),(.75,1)]:
        l=int(d);f=d-l
        def coeff(t):return 0 if t<0 else (1-r)*r**t
        def scale(a,b,sign):
            v=sum(x*iround(Q*sum((1-f)*coeff(j-i-l)+f*coeff(j-i-l-1) for j in range(a,b))) for i,x in enumerate(delta))
            return iround(sign*24*v/(m*Q))
        result.append([scale(0,m,1),scale(2*m,n,-1)])
    return result
def simulate(pid):
    idx=np.arange(32,dtype=np.uint64)[:,None]*1024+np.arange(600,dtype=np.uint64)
    ctr=np.uint64((3000000000+pid-FIRST)*32768)+idx
    v=np.uint64(0x673a9f48797ef2d5)+np.uint64(0x9e3779b97f4a7c15)*ctr
    v=(v^(v>>30))*np.uint64(0xbf58476d1ce4e5b9)
    v=(v^(v>>27))*np.uint64(0x94d049bb133111eb)
    v^=v>>31
    return v.astype('<u8',copy=False).view('u1').reshape(8,2,2,3,1600)
def likelihoods(s,l):
    # Derive via direct integration over common threshold and independent product.
    base=np.stack([256-s,s],axis=-1)[..., :,None]*np.stack([256-l,l],axis=-1)[...,None,:]
    both=np.stack([256-np.maximum(s,l),np.maximum(0,l-s),np.maximum(0,s-l),np.minimum(s,l)],-1)*256
    return np.stack([base.reshape(both.shape),both],-2)
def compute(pid):
    n,k,i,j=locate(pid)
    A,B=word(n,k,i),word(n,k,j);m=n//3
    b=evidence(A,B)
    b0=np.array(b+[b[0],b[0][::-1],[0,0]])[:,None,:]
    order=np.array([8,-8])[None,:,None]
    s=128+b0+order
    l=128+2*b0+order
    P=likelihoods(s,l)
    assert P.shape==(8,2,2,2,4) and (P.sum(-1)==65536).all()
    sim=simulate(pid)
    x=sim[:,:,:,[0,2]]<s[:,:,:,None,None];y=sim[:,:,:,[1,2]]<l[:,:,:,None,None]
    pat=x*2+y
    S=np.stack([(pat==t).sum(-1) for t in range(4)],-1)
    nom=P[0].sum(-2)
    # Compare signs using inversely projected probabilities as well as ordinary ones.
    a=nom[:,0]/131072;b2=nom[:,1]/131072
    r=a*a+b2*b2;X=2*a/(1+r);Y=2*b2/(1+r);Z=(r-1)/(1+r)
    assert np.max(abs(X/(1-Z)-a))<1e-12 and np.max(abs(Y/(1-Z)-b2))<1e-12
    action=np.sign(nom[:,0]-nom[:,1])
    assert np.array_equal(action,np.sign(X-Y))
    def marginal(axes):
        t=nom.reshape(2,2,2,2).sum(axis=axes)
        decision=np.sign(t[:,0]-t[:,1])
        return np.repeat(decision,2,axis=1) if axes==3 else np.tile(decision,(1,2))
    short=marginal(3);long=marginal(2)
    tag=np.array([1,-1])[None,:,None,None]
    def stats(data):
        z=[(data*(1+tag*act[:,None,None,:])).sum((1,2,3,4)) for act in [action,short,long]]
        z.append((data*2*abs(action[:,None,None,:])).sum((1,2,3,4)))
        z.append((data*tag*np.array([0,1,-1,0])).sum((1,2,3,4)))
        return np.array(z).T
    ex=stats(P);sa=stats(S)
    sub=(P*(1+tag*action[:,None,None,:])).sum((1,2,4))
    D=1048576;T=25600
    def passes(x,scale):
        return bool((20*x[:4,0]>=11*scale).all() and (2*x[:4,3]>=scale).all() and 2*x[4,0]>=scale)
    variation=lambda a:sum(abs(i-j) for i,j in zip(a,a[1:]))
    turns=lambda a:sum(i!=j for i,j in zip(a,a[1:]))
    p=passes(ex,D)
    flags=[p,p and min(ex[:4,0]-ex[:4,2])*100>=D,passes(sa,T),
        20*ex[4,0]>=11*D and 2*ex[4,3]>=D,
        20*ex[3,0]>=11*D and 2*ex[3,3]>=D,2*min(ex[:4,0])<D,min(sub[:4,0])*40>=11*D,min(sub[:4,1])*40>=11*D]
    bit=sum(int(q)<<i for i,q in enumerate(flags))
    assert ex[0,0]+ex[6,0]==D and ex[7,0]==D//2 and np.array_equal(ex[0],ex[5])
    rows=[]
    for e,name in enumerate(envnames):
        rows.append(dict(environment=name,exact=(ex[e]/D).tolist(),sampled=(sa[e]/T).tolist(),
                         independent=sub[e,0]*2/D,shared=sub[e,1]*2/D))
    return dict(phase=pid,n=n,k=k,indices=[i,j],A=A,B=B,rounded_evidence=b,
         flags=bit,primary=p,masked_finish=bool(b[0][0]),stretched=bool(flags[3]),fixed_slow=bool(flags[4]),decisions=action.tolist(),
         sphere=dict(X=X.tolist(),Y=Y.tolist(),Z=Z.tolist()),results=rows,
         exact_int=ex.tolist(),sample_int=sa.tolist(),raw_counts=S.tolist(),thresholds=np.stack([s,l],axis=-1).tolist())
def blocks():
    return sorted((out/'ledger').glob('*.json'))
@lru_cache(2)
def unpack(path):return gzip.decompress(path.read_bytes())
def stored(pid):
    paths=blocks()
    if not paths:return None
    j=bisect.bisect_right([int(p.name[:10]) for p in paths],pid)-1
    if j<0:return None
    f=paths[j];h=json.loads(f.read_text())
    if h['first']<=pid<=h['last']:return unpack(f.with_suffix('.bin.gz'))[pid-h['first']]
    return None
def render(x):
    print('UAD',x['phase'],'• Duration and resolution')
    print('Parent question — Does a longer presentation change which timing designs pass?')
    print('Who — Simulated E and W observers, balanced by serving order. No human responses.')
    symbols=lambda v:''.join('LMH'[a+1] for a in v)
    print('What — Can the two rules be separated for A',symbols(x['A']),'and B',symbols(x['B']),'? L, M, H mean −1, 0 and +1 units.')
    print('Where — Matched total and identical histograms at the program source. The delayed trace can extend beyond the last slot.')
    print('When — Evaluate the first and final thirds. Compare short and long waits for each case.')
    print('How — 102,400 cases. Fit by exact nominal likelihood. The UAD sphere preserves all likelihood orders, including ties.')
    print('Why — Rounded opening and weak-end evidence by physical environment',x['rounded_evidence'])
    print('If — Transfer the same rule to different mixing, delay and order effects. Negative controls come last.')
    print('Scores include half credit on ties. Order of columns is exact joint, short, long, joint coverage, sampled joint, independent and shared joint.')
    for r in x['results']:
        v=r['exact'][:4]+[r['sampled'][0],r['independent'],r['shared']]
        print(f"{r['environment']:22s}",' '.join(f'{y:7.2%}' for y in v))
    print('Check 1 • Direct evidence separates the rules' if x['results'][0]['exact'][0]>.5 else 'Check 1 • No direct likelihood separation.')
    print('Check 2 • Worst joint accuracy at fixed total duration',format(min(t['exact'][0] for t in x['results'][:4]),'.2%'))
    print('Check 3 • Stretch delivery',format(x['results'][4]['exact'][0],'.2%'),'and shared noise minimum',format(min(t['shared'] for t in x['results'][:4]),'.2%'))
    print('Check 4 • Scale and duration are observationally identical. Swapping labels reverses the advantage. Null accuracy is exactly 50%.')
    print('Can —', 'Pass under the assumed model.' if x['primary'] else 'Fails the prespecified screen for this setting.')
    if x['primary'] and x['masked_finish']:print('Next question — Can hardware reproduce both openings and their common ending? Wait for bench evidence.')
    elif x['primary']:print('Next question — Can the comparison survive identical endings and matched switching? This pair does not qualify for that branch.')
    else:print('Stop here. A pass needs ≥55% accuracy and ≥50% coverage under all four physical settings, and ≥50% accuracy under stretched presentation.')
    print('No verdict about sensation, a biological mechanism, or consciousness follows.')
    print('Ledger byte',x['flags'])
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('phase',type=int);ap.add_argument('--json',action='store_true')
    opt=ap.parse_args()
    x=compute(opt.phase);found=stored(opt.phase)
    if found is not None:assert found==x['flags']
    else:print('Computed prospectively. No local ledger byte for this ID.',file=sys.stderr)
    if opt.json: print(json.dumps(x,indent=2))
    else:render(x)

"""Independent NumPy replay of a control-task experiment."""
from pathlib import Path
import json,numpy as np,gzip,argparse,sys
from functools import lru_cache
FIRST=1052093594;STOP=FIRST+100000000
src=Path(__file__).resolve().parent
out=src.parents[1]/'results'/'visual_control'
names=['nominal','centered','attenuated','eroded specificity','matched mechanisms','no cues','swapped','map only']
def dice(pid):
    ctr=np.arange(64,dtype=np.uint64)[:,None]*512+np.arange(312,dtype=np.uint64)
    ctr+=np.uint64((2000000000+pid-FIRST)*32768)
    v=0x673a9f48797ef2d5+np.uint64(0x9e3779b97f4a7c15)*ctr
    v=(v^(v>>30))*np.uint64(0xbf58476d1ce4e5b9)
    v=(v^(v>>27))*np.uint64(0x94d049bb133111eb)
    v^=v>>31
    return v.astype('<u8',copy=False).view('u1').reshape(8,4,2,3,832)
def solve(pid):
    if not FIRST<=pid<STOP: raise ValueError('outside planned range')
    vals=[a+b*int(d) for a,b,d in zip((8,8,0,8,8,0,-9,-9),(4,4,4,4,4,4,2,2),f'{pid-FIRST:08d}')]
    h,j,P,Q,M,N,b,f=vals
    cue=np.array([-1,-1,1,1])[None,:,None]
    phys=np.tile([-1,1,-1,1],(8,1))[:,:,None];phys[1]=0
    def shifts(a,d,u,v):
        return np.array([[a,d],[a,d],[a//2,d//2],[a+u,d+v],[(a+d)//2]*2,[0,0],[d,a],[32,32]])[:,None,:]
    s=128+phys*h+cue*b+shifts(P,Q,12,-8)
    t=128+phys*j+cue*f+shifts(M,N,-8,12)
    t[7]=s[7]
    assert np.all((t>0)&(s>0)&(s<256)&(t<256))
    indep=np.stack([(256-s)*(256-t),(256-s)*t,s*(256-t),s*t],axis=-1)
    shared=256*np.stack([256-np.maximum(s,t),np.maximum(t-s,0),np.maximum(s-t,0),np.minimum(t,s)],axis=-1)
    x=np.stack([indep,shared],axis=-2)
    rnd=dice(pid)
    pair=(rnd[:,:,:,[0,2]]<s[:,:,:,None,None])*2+(rnd[:,:,:,[1,2]]<t[:,:,:,None,None])
    draws=np.stack([(pair==a).sum(axis=-1) for a in range(4)],axis=-1)
    nom=x[0].sum(axis=-2)
    u,v=nom[:,0]/131072,nom[:,1]/131072
    r=u*u+v*v
    X,Y,Z=2*u/(1+r),2*v/(1+r),(r-1)/(r+1)
    assert np.allclose(X/(1-Z),u) and np.allclose(Y/(1-Z),v)
    diff=np.sign(u-v); assert np.array_equal(diff,np.sign(X-Y))
    a=nom.reshape(4,2,2,2)
    m0,m1=a.sum(3),a.sum(2)
    first=np.repeat(np.sign(m0[:,0]-m0[:,1]),2,axis=-1)
    second=np.tile(np.sign(m1[:,0]-m1[:,1]),(1,2))
    tag=np.array([1,-1])[None,:,None,None]
    weights=[(1+tag*act[:,None,None,:]).astype(int) for act in [diff,first,second]]+[(2*abs(diff[:,None,None,:])).astype(int)]
    def scores(c):return np.stack([(c*w).sum((1,2,3,4)) for w in weights],axis=-1)
    A=scores(x);B=scores(draws);D=2097152;S=26624
    sep=(x*weights[0]).sum((1,2,4))
    assert 2*A[4,0]==2*A[5,0]==2*A[7,0]==A[0,0]+A[6,0]==D
    def ok(v,z):return bool(min(v[:3,0])*20>=11*z and min(v[:3,3])*2>=z and 2*v[3,0]>=z)
    main=ok(A,D)
    flags=[main,main and min(A[:3,0]-A[:3,1:3].max(1))*100>=D,ok(B,S),Q>P and M>N,2*A[3,0]<D,
            2*min(A[:3,0])<D,min(sep[:3,0])*40>=11*D,min(sep[:3,1])*40>=11*D]
    return dict(phase=pid,parameters=vals,primary=main,flags=sum(int(q)<<i for i,q in enumerate(flags)),
     exact=(A/D).tolist(),sampled=(B/S).tolist(),dependence=(sep*2/D).tolist(),thresholds=np.stack([s,t],-1).tolist(),
     pattern_counts=draws.tolist(),exact_int=A.tolist(),sample_int=B.tolist(),decisions=diff.tolist(),
     chart=dict(X=X.tolist(),Y=Y.tolist(),Z=Z.tolist()))
@lru_cache(1)
def cached(key):
    file=out/'ledger'/f'{key:010d}-{key+3999999:010d}.bin.gz'
    return gzip.decompress(file.read_bytes()) if file.exists() else None
def stored(pid):
    a=(pid-FIRST)%4000000
    r=cached(pid-a)
    return None if r is None else r[a]
def describe(x):
    print('UAD',x['phase'],'• Can late-cue and reference-matching controls identify different explanations?')
    print('Parent question — A location mark moved toward a seen contact. Is a shift in sensation necessary to model this answer?')
    print('Who — 106,496 artificial cases with equal sensory-shift and report-bias labels.')
    print('What — Physical sensitivities, cue terms and side biases h j P Q M N b f:',x['parameters'])
    print('Where — A later picture followed by a location judgment and a matching task with uncued references.')
    print('When — Set the classifier using the nominal law, then reuse it unchanged in all environments.')
    print('How — Compare exact and simulated likelihood decisions. The spherical chart preserves all nominal orders. Ties abstain with half credit.')
    print('Why — Exact joint, late, match, joint coverage, sampled joint, independent and shared accuracy in order')
    for name,r,s,t in zip(names,x['exact'],x['sampled'],x['dependence']):
        print(f'{name:22s}', ' '.join(f'{y:7.2%}' for y in [*r,s[0],*t]))
    print('Check 1 • Best single-task accuracy in the nominal setting',format(max(x['exact'][0][1:3]),'.2%'))
    print('Check 2 • Worst joint performance in the first three settings',format(min(q[0] for q in x['exact'][:3]),'.2%'))
    print('Check 3 • Eroding control specificity gives',format(x['exact'][3][0],'.2%'))
    print('Check 4 • Matched mechanisms, no cues and map-only tests tie at chance. Exchanging the labels reverses any advantage.')
    print('If — If both mechanisms have the same observable probabilities, the data cannot identify one.')
    print('Can —', 'The model passes. Next check whether calibration supports these response laws.' if x['primary'] else 'The prespecified screen fails. Stop before attributing a mechanism.')
    print('A pass still requires independent measures of actual delivery, cue transfer and interference. No experience labels are known in human data.')
    print('Ledger byte',x['flags'])
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('phase',type=int);ap.add_argument('--json',action='store_true')
    o=ap.parse_args();x=solve(o.phase);z=stored(o.phase)
    if z is not None:assert z==x['flags']
    else:print('No local decision byte.',file=sys.stderr)
    if o.json:print(json.dumps(x,indent=2))
    else:describe(x)

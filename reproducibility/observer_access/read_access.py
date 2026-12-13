"""Independent NumPy replay of a control-task experiment."""
from pathlib import Path
import json,numpy as np,gzip,argparse,sys
from functools import lru_cache
FIRST=1785194879;STOP=FIRST+256000000
src=Path(__file__).resolve().parent
out=src.parents[1]/'results'/'observer_access'
names=['nominal','extra half-turn','weaker signal','eroded specificity','equalized','table lookup','swapped','fully revealed']
def dice(pid):
    ctr=np.arange(64,dtype=np.uint64)[:,None]*512+np.arange(312,dtype=np.uint64)
    ctr+=np.uint64((4000000000+pid-FIRST)*32768)
    v=0x673a9f48797ef2d5+np.uint64(0x9e3779b97f4a7c15)*ctr
    v=(v^(v>>30))*np.uint64(0xbf58476d1ce4e5b9)
    v=(v^(v>>27))*np.uint64(0x94d049bb133111eb)
    v^=v>>31
    return v.astype('<u8',copy=False).view('u1').reshape(8,4,2,3,832)
def solve(pid):
    if not FIRST<=pid<STOP: raise ValueError('outside planned range')
    levels=(20,20,20,20,4,4,10,10)
    vals=list(map(int,np.unravel_index(pid-FIRST,levels)))
    c=np.array(vals[:4])+1
    heading=vals[5]
    strength=12+8*np.array(vals[6:])
    def dec(h,access):
        w=c.copy()
        if access:w[vals[4]]=0
        v=np.roll(w,-h)
        queries=np.array([[1,0,1,0],[1,1,0,0],[1,0,0,0]])
        return np.array([np.argmin(abs(2*queries@v-v.sum())),np.argmax(v)])
    disagreement=np.array([dec(h,False)!=dec(h,True) for h in range(4)])
    gap=disagreement[(heading+np.arange(4))%4].copy()
    diagnostic=bool(gap[:2].any(axis=1).all())
    gap[2:]=False
    v=np.full((8,4,2,2),192,dtype=int)
    for e in range(7):
        mask=gap.copy()
        if e==1:mask[:2]=disagreement[(heading+2+np.arange(2))%4]
        z=[strength,strength,strength//2,strength-32,strength*0,strength,-strength][e]
        for j in [0,1]:
            v[e,:,j]=np.where(mask,128+z*(1 if j==0 or e==5 else -1),192)
    s,t=v[...,0],v[...,1]
    vals=(c.tolist()+vals[4:6]+strength.tolist())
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
    flags=[main,main and min(A[:3,0]-A[:3,1:3].max(1))*100>=D,ok(B,S),diagnostic,2*A[3,0]<D,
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
    print('UAD',x['phase'],'• Does access to a hidden message affect a decision?')
    print('Parent question — Which scenes reveal whether a solver uses the observer’s private evidence?')
    print('Who — 106,496 artificial cases with equal observer and narrator labels.')
    print('What — Weights N E S W, excluded index, heading index, probe and move strengths',x['parameters'])
    print('Where — Four cells cover two headings and two access states. Zero indexes north, then clockwise.')
    print('When — Set the classifier using the nominal law, then reuse it unchanged in all environments.')
    print('How — Compare exact and simulated likelihood decisions. The spherical chart preserves all nominal orders. Ties abstain with half credit.')
    print('Why — Exact joint, probe, move, joint coverage, sampled joint, independent and shared accuracy in order')
    for name,r,s,t in zip(names,x['exact'],x['sampled'],x['dependence']):
        print(f'{name:22s}', ' '.join(f'{y:7.2%}' for y in [*r,s[0],*t]))
    print('Check 1 • Best single-task accuracy in the nominal setting',format(max(x['exact'][0][1:3]),'.2%'))
    print('Check 2 • Worst joint performance in the first three settings',format(min(q[0] for q in x['exact'][:3]),'.2%'))
    print('Check 3 • Eroding control specificity gives',format(x['exact'][3][0],'.2%'))
    print('Check 4 • Equalized, lookup and fully revealed tests tie at chance. Exchanging the labels reverses any advantage.')
    print('If — If both mechanisms have the same observable probabilities, the data cannot identify one.')
    print('Can —', 'The model passes. Next check whether calibration supports these response laws.' if x['primary'] else 'The prespecified screen fails. Stop before attributing a mechanism.')
    print('A pass still requires independent measures of who saw the message and whether the tasks were understood. No experience labels are known in human data.')
    print('Ledger byte',x['flags'])
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('phase',type=int);ap.add_argument('--json',action='store_true')
    o=ap.parse_args();x=solve(o.phase);z=stored(o.phase)
    if z is not None:assert z==x['flags']
    else:print('No local decision byte.',file=sys.stderr)
    if o.json:print(json.dumps(x,indent=2))
    else:describe(x)

"""After seeing the primary counts, vary common-noise weight on all exact passes.
Keep the frozen classifier fixed. Each score and coverage is affine in this weight.
"""
from read_control import *
def evaluate(idx):
    d=(idx[:,None]//10**np.arange(7,-1,-1)%10).T[:,:,None,None]
    h,j,P,Q,M,N,b,f=[a+t*j for j,a,t in zip(d,(8,8,0,8,8,0,-9,-9),(4,4,4,4,4,4,2,2))]
    c=np.array([-1,-1,1,1])[:,None];x=np.array([-1,1,-1,1])[:,None]
    lo=np.zeros(len(idx));hi=np.ones(len(idx))
    def constrain(v,bound):
        # integer numerators for a score on independent and shared trials
        u,vv=v.T
        shift=vv-u
        crossing=np.divide(bound-u,shift,out=np.zeros(len(idx)),where=shift!=0)
        lo[:]=np.where(shift>0,np.maximum(lo,crossing),lo)
        hi[:]=np.where(shift<0,np.minimum(hi,crossing),hi)
        assert np.all((shift!=0)|(u>=bound))
    for e in range(4):
        u=np.concatenate([P,Q],axis=2);v=np.concatenate([M,N],axis=2)
        if e==2:u=u//2;v=v//2
        if e==3:u=u+[12,-8];v=v+[-8,12]
        a=128+b*c+h*x*(e!=1)+u
        r=128+f*c+j*x*(e!=1)+v
        both=np.stack([a*r,256*np.minimum(a,r)],-1)
        law=np.stack([65536-256*(a+r)[...,None]+both,256*r[...,None]-both,256*a[...,None]-both,both],-1)
        if not e:
            nom=law.sum(3)
            rule=np.sign(nom[:,:,0]-nom[:,:,1])
            wt=rule[:,:,None,None,:]*np.array([1,-1])[None,None,:,None,None]
        score=(law*(1+wt)).sum((1,2,4))
        cov=(law*abs(wt)*2).sum((1,2,4))
        D=2**20
        constrain(20*score,(11 if e<3 else 10)*D)
        if e<3:constrain(2*cov,D)
    assert (lo<=.5).all() and (hi>=.5).all() and (lo>0).all()
    return np.stack([idx+FIRST,lo,hi],1)
zs=[]
for f in sorted((out/'ledger').glob('*.bin.gz')):
    data=np.frombuffer(gzip.decompress(f.read_bytes()),dtype='u1')
    rank=np.flatnonzero(data&1)+int(f.name[:10])-FIRST
    for i in range(0,len(rank),5000):zs.append(evaluate(rank[i:i+5000]))
allp=np.concatenate(zs)
assert len(allp)==json.loads((out/'summary.json').read_text())['exact_pass']
ans=dict(passes=len(allp),fraction_of_common_noise_needed=dict(zip(['min','p25','median','p75','max'],np.quantile(allp[:,1],[0,.25,.5,.75,1]))),
         smallest_requirement=int(allp[allp[:,1].argmin(),0]),
         keep_fixed_classifier={str(w/10):int(((allp[:,1]<=w/10)&(allp[:,2]>=w/10)).sum()) for w in range(11)})
print(ans)
(out/'dependence.json').write_text(json.dumps(ans,indent=2)+'\n')

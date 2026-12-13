"""Exploratory exact follow-up after the first part of the primary grid.
Enumerate the subset with identical final thirds. Check nested controls and
an ordered classifier equivalence over all 97 x 97 possible b pairs."""
import math,itertools,collections,json,sys
from read import *
def proof():
    z=np.arange(-48,49);tied=np.zeros(4,int)
    for o in [120,136]:
        a=likelihoods(o+z,o+2*z).sum(axis=1)
        dirs=np.diff(a,axis=0)*np.array([-1,1,-1,1])
        assert np.all(dirs>0)
        for i,x in enumerate(z):
            b=np.sign(a[i]-a)
            assert np.array_equal(b,np.sign(x-z)[:,None]*np.array([-1,1,-1,1]))
        print('order baseline',o,'minimum signed integer differences',dirs.min(axis=0))
        tied+=dirs.min(axis=0)
    return dict(ordered_pairs_per_order=len(z)**2,orders=2,all_joint_actions_equal_long=True)
def enumerate_words(n,k):
    for low in itertools.combinations(range(n),k):
        for high in itertools.combinations([a for a in range(n) if a not in low],k):
            yield tuple(-1 if i in low else 1 if i in high else 0 for i in range(n))
def scan():
    outrows=[]
    for start,n,k,N in groups():
        m=n//3
        v=np.array(sorted(enumerate_words(n,k)),dtype=np.int64)
        assert len(v)==N
        freq=collections.defaultdict(list)
        for i,q in enumerate(v):
            freq[tuple(q[2*m:])].append(i)
        ar=np.diff(v,axis=1)
        turn=(ar!=0).sum(axis=1);tv=abs(ar).sum(axis=1)
        Z=[];D=4**n
        for r,d in [(0,0),(2,0),(2,1),(3,1)]:
            sig=np.zeros_like(v);g=0
            for t in range(n):
                g=(r*g+(4-r)*v[:,t]*D)//4
                if t+d<n:sig[:,t+d]=g
            Z.extend([sig[:,:m].sum(1),-sig[:,2*m:].sum(1)])
        Z=np.stack(Z,axis=1)
        acc={a:[0,0,0,None,None,None] for a in ('matched_last','same_start','switches','variation')}
        pairs=0
        for idx in freq.values():
            if len(idx)<2:continue
            ii=np.array(idx)
            i,j=(ii[jj] for jj in np.triu_indices(len(ii),1))
            d=Z[i]-Z[j]
            b=np.sign(d)*((24*abs(d)+D*m//2)//(D*m))
            direction=np.sign(b[:,0]-b[:,1])
            score=direction[:,None]*(b[:,::2]-b[:,1::2])
            gap=score.min(axis=1)
            early=b[:,0]!=0
            no_delay=score[:,:2].min(axis=1)
            assert (b[:,1]==0).all()
            loc=start+i*(2*N-i-1)//2+j-i-1
            var=tv[i]+tv[j];pairs+=len(i)
            same=early&(v[i,0]==v[j,0])
            switches=same&(turn[i]==turn[j])
            for label,mask in [('matched_last',early),('same_start',same),('switches',switches),('variation',switches&(tv[i]==tv[j]))]:
                if not mask.any():continue
                rec=acc[label]
                rec[0]+=int(mask.sum());rec[1]+=int((mask&(gap>=13)).sum());rec[2]+=int((mask&(no_delay>=13)).sum())
                for slot,measure in enumerate([gap,no_delay,score[:,0]],start=3):
                    f=np.flatnonzero(mask&(measure==measure[mask].max()))
                    f=f[var[f]==var[f].min()]
                    best=int(f[loc[f].argmin()])
                    info=[int(measure[best]),-int(var[best]),-int(loc[best])]
                    if rec[slot] is None or info>rec[slot]:rec[slot]=info
        for label,rec in acc.items():
            row=dict(n=n,k=k,restriction=label,all_with_same_tail=pairs,eligible=rec[0],pass_full=rec[1],pass_no_delay=rec[2])
            for mode,best in zip(('full','no_delay','ideal'),rec[3:]):
                if not best:continue
                pid=-best[-1];score=.5+best[0]/256
                x=compute(pid)
                t=min(q['exact'][0] for q in x['results'][:dict(full=4,no_delay=2,ideal=1)[mode]])
                assert abs(t-score)<1e-12
                row[mode]=dict(phase=pid,score=score,variation=-best[1])
            outrows.append(row)
        print(n,k,acc['variation'][:3],flush=True)
    return outrows
if __name__=='__main__':
    summary=proof();summary['by_group']=scan()
    (out/'matched_ending.json').write_text(json.dumps(summary,indent=2)+'\n')

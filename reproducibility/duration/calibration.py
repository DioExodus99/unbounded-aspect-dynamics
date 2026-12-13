"""Post-screen check on the longest presentation in each group.
Condition on passing without response rounding at that duration first.
The perturbations are design sensitivities, not estimates of actual equipment.
"""
from followup import *
def pool(n):
    m=n//3;t=n*100//12
    W=np.vstack([weights(n,e,t) for e in range(4)]).T
    ids=[];cols=[]
    for start,h,k,size in groups():
        if h!=n:continue
        p,ends=ordered(n,k)
        x=p.astype(np.int64)
        code=(np.diff(x)!=0).sum(1)*100+abs(np.diff(x)).sum(1)
        z=x@W
        for i,j in pairs(z[:,6]-z[:,7],code,(Q*m)//2):
            raw=z[i]-z[j]
            good=np.all(5*24*(raw[:,::2]-raw[:,1::2])>=64*m*Q,axis=1)
            if not good.any():continue
            a=np.minimum(i,j)[good];b=np.maximum(i,j)[good]
            ids.extend((start+np.r_[0,ends][a]+b-a-1).tolist())
            cols.append(x[i[good]]-x[j[good]])
    if not ids:return np.zeros(0,int),np.zeros((0,n))
    return np.array(ids),np.concatenate(cols)
def signal(n,e,slow,lag):
    m=n//3
    r=0 if e==0 else (.75 if e==3 else .5)**(1/slow)
    d=lag if e>=2 else 0
    result=[]
    for k in range(n):
        x=np.eye(n)[k];v=0;ys=[0.]
        for a in x:v=r*v+(1-r)*a;ys.append(v)
        delayed=np.interp(np.arange(1,n+1)-d,np.arange(n+1),ys,left=0)
        result.append(24*(delayed[:m].sum()+delayed[-m:].sum())/m)
    return np.array(result)
def stress(n):
    ids,delta=pool(n)
    expected=int(next(r['continuous'] for r in csv.DictReader((out/'sensitivity.csv').read_text().splitlines()) if int(r['n'])==n and int(r['percent'])==n*100//12))
    assert expected==len(ids)==len(set(ids))
    if not expected:return []
    report=[]
    for pct in [0,5,10,15,20]:
        f=[1.] if not pct else [1-pct/100,1.,1+pct/100]
        cards=np.array([signal(n,e,s,t)*a for e in range(4) for s,t,a in itertools.product(f,repeat=3)])
        score=.5+(delta@cards.T).min(1)/256
        good=score>=.55
        best=np.lexsort((ids,-score))[0]
        pid=int(ids[best])
        n,k,i,j=locate(pid)
        rec=dict(n=n,variation_percent=pct,baseline=expected,pass_all=int(good.sum()),
          distinct_traces=int(len(np.unique(delta[good],axis=0))),best_phase=pid,best_minimum=float(score[best]),
          A=''.join('LMH'[q+1] for q in word(n,k,i)),B=''.join('LMH'[q+1] for q in word(n,k,j)))
        print(n,pct,expected,good.sum(),pid,round(score[best],6),flush=True)
        report.append(rec)
        if n==21 and pct==15:
            survivors=[]
            for u in np.flatnonzero(good):
                pid=int(ids[u])
                n,k,i,j=locate(pid)
                A=np.array(word(n,k,i));B=np.array(word(n,k,j))
                assert np.array_equal(delta[u],(A-B)*np.sign((A-B)[:n//3].sum()))
                survivors.append(dict(phase=pid,A=A.tolist(),B=B.tolist(),min_accuracy=float(score[u]),
                    directed_signal=delta[u].tolist()))
            (out/'survivors.json').write_text(json.dumps(survivors,indent=2)+'\n')
    return report
if __name__=='__main__':
    rows=sum((stress(n) for n in (15,18,21)),[])
    with (out/'calibration.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)

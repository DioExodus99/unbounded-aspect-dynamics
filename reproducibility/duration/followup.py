"""Exploratory exact-duration search, after the coarse grid was partly scored.
Checks a necessary upper bound in the discretized model and searches for witnesses.
This conditional search earns no new phase IDs.
"""
from read import *
import csv
from decimal import Decimal,localcontext
Q=2**24
def weights(n,e,percent):
    # 100% is one original total time window. 100*n/12% is one original step per slot.
    with localcontext() as ctx:
        ctx.prec=60
        u=Decimal(12*percent)/Decimal(100*n)
        r=Decimal(0) if not e else (Decimal('.75') if e==3 else Decimal('.5'))**u
        lag=1/u if e>1 else Decimal(0);l=int(lag);f=lag-l;m=n//3
        a=[];b=[]
        for i in range(n):
            def partial(t):
                def at(j):return (1-r**j) if j>0 else Decimal(0)
                return (1-f)*at(t-i-l)+f*at(t-i-l-1)
            a.append(int(Q*partial(m)+Decimal('.5')))
            b.append(-int(Q*(partial(n)-partial(2*m))+Decimal('.5')))
    return np.array([a,b],dtype=np.int64)
def bound(W,n):
    m=n//3
    c=(W[0]-W[1])[1:2*m];middle=sorted(c)[m-1]
    # 24/(m Q) sum (c - median) d with |d| <= 2, sum d = 0.
    top=48*sum(int(abs(a-middle)) for a in c)
    return int(top),int(Q*m)
def up(p,m):
    return np.sign(p)*((24*abs(p)+Q*m//2)//(Q*m))
def pairs(v,code,threshold):
    # Scan groups with identical transition and variation totals. For each pair
    # only the orientation with a positive unrounded difference is inspected.
    boundary=np.flatnonzero(np.r_[True,code[1:]!=code[:-1],True])
    for j,k in zip(boundary[:-1],boundary[1:]):
        y=v[j:k]
        if y.max()-y.min()<threshold:continue
        q=np.argsort(y,kind='stable')+j
        targets=np.searchsorted(v[q],v[q]-threshold,side='right')
        ii=np.flatnonzero(targets)
        a=np.repeat(q[ii],targets[ii])
        b=np.concatenate([q[:targets[t]] for t in ii])
        assert (v[a]-v[b]>=threshold).all()
        yield a,b
def test(n,g):
    m=n//3
    W=weights(n,3,g)
    num,den=bound(W,n)
    rec=dict(n=n,percent=g,bound_numerator=num,bound_denominator=den,raw_max=num/den,
        rounded_upper=num//den+1,pairs_checked=0,slow_pass=0,all_four_pass=0,witness=None)
    if num<12*den:return rec
    allW=np.stack([weights(n,e,g) for e in range(4)]+[weights(n,3,100*n//12)]).reshape(-1,n).T
    for start,h,k,size in groups():
        if h!=n:continue
        profiles,end=ordered(n,k)
        x=profiles.astype(np.int64)
        slow=x@(W[0]-W[1])
        if slow.max()-slow.min()<den//2:continue
        changes=np.diff(x,axis=1)
        code=(changes!=0).sum(1)*100+abs(changes).sum(1)
        Z=x@allW
        for a,b in pairs(slow,code,den//2):
            rec['pairs_checked']+=len(a)
            scores=up(Z[a]-Z[b],m).reshape(-1,5,2)
            diff=scores[:,:,0]-scores[:,:,1]
            rec['slow_pass']+=int(((diff[:,3]>=13)&(diff[:,0]>0)).sum())
            good=(diff[:,:4]>=13).all(1)&(diff[:,4]>=0)
            rec['all_four_pass']+=int(good.sum())
            if good.any() and rec['witness'] is None:
                r=np.flatnonzero(good)[0]
                i,j=sorted([int(a[r]),int(b[r])])
                pid=int(start+(end[i-1] if i else 0)+j-i-1)
                assert locate(pid)==(n,k,i,j)
                rec['witness']=dict(phase=pid,A=x[i].tolist(),B=x[j].tolist(),accuracy=(.5+diff[r]/256).tolist())
    return rec
if __name__=='__main__':
    rows=[];summary=[]
    for n in (15,18,21):
        # The earliest feasible point on this grid and the endpoint are scored.
        found=None
        for g in range(100,100*n//12+1):
            if found and g!=100*n//12:continue
            res=test(n,g);rows.append(res)
            if res['all_four_pass'] and not found:found=res
        summary.append(dict(n=n,earliest=found,stretched_endpoint=rows[-1]))
        print(n,'first',None if not found else (found['percent'],found['all_four_pass']),'endpoint',rows[-1]['slow_pass'],flush=True)
    (out/'time_extension.json').write_text(json.dumps(summary,indent=2)+'\n')
    with (out/'time_bound.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows:
            if r['witness']:r['witness']=r['witness']['phase']
            w.writerow(r)

"""Check every duration on the integer percentage grid, remove response discretization,
and verify selected examples via a separate direct convolution. Exploratory only."""
from followup import *
def enumerate_curves(n):
    top=100*n//12
    u=[weights(n,e,g) for g in range(100,top+1) for e in range(4)]
    mat=np.stack([np.concatenate([*u[4*i:4*i+4],u[-1]],0).T for i in range(top-99)])
    m=n//3;den=Q*m
    K=np.max(abs(mat))
    assert K<=Q
    rows=[dict(n=n,percent=g,rounded=0,continuous=0,both=0,worst_at_fixed=0.,peak_rounded=0.,peak_continuous=0.,first_continuous_id=None) for g in range(100,top+1)]
    for start,h,k,size in groups():
        if h!=n:continue
        profiles,end=ordered(n,k);x=profiles.astype(np.int64);change=np.diff(x,axis=1)
        code=(change!=0).sum(1)*100+abs(change).sum(1)
        for pos,coeff in enumerate(mat):
            bound_num,_=bound(coeff.T[6:8],n)
            rec=rows[pos]
            rec['worst_at_fixed']=bound_num/den
            if bound_num<12*den:continue
            slow=x@(coeff[:,6]-coeff[:,7])
            if slow.max()-slow.min()<den//2:continue
            Z=x@coeff
            for a,b in pairs(slow,code,den//2):
                values=Z[a]-Z[b]
                integer=up(values,m).reshape(-1,5,2)
                r=integer[:,:,0]-integer[:,:,1]
                c=24*(values[:,::2]-values[:,1::2])
                flag=(r[:,:4]>=13).all(1)&(r[:,4]>=0)
                good=(5*c[:,:4]>=64*den).all(1)&(c[:,4]>=0)
                rec['rounded']+=int(flag.sum());rec['continuous']+=int(good.sum())
                rec['both']+=int((good&flag).sum())
                if good.any() and rec['first_continuous_id'] is None:
                    p=np.flatnonzero(good)[0]
                    i,j=sorted([int(a[p]),int(b[p])])
                    rec['first_continuous_id']=int(start+(end[i-1] if i else 0)+j-i-1)
                # These maxima are over pairs surviving the necessary bound only.
                rec['peak_rounded']=float(max(rec['peak_rounded'],r[:,:4].min(1).max()/256+.5))
                rec['peak_continuous']=float(max(rec['peak_continuous'],c[:,:4].min(1).max()/den/256+.5))
    for z in rows:
        z['unrounded_upper_gap']=z.pop('worst_at_fixed')
        del z['peak_rounded'],z['peak_continuous']
    return rows
def check_witness(pid,g):
    n,k,i,j=locate(pid);A=word(n,k,i);B=word(n,k,j)
    d=np.subtract(A,B);m=n//3
    assert sum(d)==0 and d[0]==0 and not d[2*m:].any()
    result=[]
    for e in range(4):
        u=12*g/(100*n)
        r=0 if e==0 else (.5 if e<3 else .75)**u
        lag=0 if e<2 else 1/u
        v=0;state=[0.]
        for a in d:
            v=r*v+(1-r)*a;state.append(v)
        z=np.interp(np.arange(1,n+1)-lag,np.arange(n+1),state,left=0.)
        expected=24*np.array([z[:m].sum(),-z[-m:].sum()])/m
        exact=24*(weights(n,e,g)@d)/(m*Q)
        assert np.max(abs(exact-expected))<1e-5
        result.append(float((exact[0]-exact[1])*np.sign(sum(d[:m]))/256+.5))
    return min(result)
if __name__=='__main__':
    rows=[];check=[]
    for s in json.loads((out/'time_extension.json').read_text()):
        a=enumerate_curves(s['n']);rows.extend(a)
        x=next((r for r in a if r['rounded']),None);y=next((r for r in a if r['continuous']),None)
        assert (x is None)==(s['earliest'] is None)
        assert s['stretched_endpoint']['all_four_pass']==a[-1]['rounded']
        z={'n':s['n'],'first_rounded':x,'first_continuous':y}
        if x:
            assert x['percent']==s['earliest']['percent']
            z['rounded_witness_continuous_score']=check_witness(s['earliest']['witness']['phase'],x['percent'])
        if y:
            z['continuous_witness_score']=check_witness(y['first_continuous_id'],y['percent'])
            assert z['continuous_witness_score']>=.55
        print(z,flush=True)
        check.append(z)
    (out/'sensitivity.json').write_text(json.dumps(check,indent=2)+'\n')
    with (out/'sensitivity.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n');w.writeheader();w.writerows(rows)

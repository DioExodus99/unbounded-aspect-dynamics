"""Aggregation, exact profile checks and specified comparisons. Use Python 3.11+."""
from ledgers import *
import csv, json

def save(name,columns,rows):
    with (OUT/(name+'.tsv')).open('w') as fh:
        w=csv.writer(fh,delimiter='\t',lineterminator='\n')
        w.writerow(columns.split())
        for row in rows:
            assert len(row)==len(columns.split()),name
            w.writerow([f'{x:.9f}' if isinstance(x,float) else x for x in row])

def geometry(q,ids):
    r=q[:,:,:-1].sum(-1)
    u=q[:,:,:-1]/r[:,:,None]
    cond=np.sqrt(u[0]*u[1]).sum(-1)
    avail=np.sqrt(r.prod(0))+np.sqrt((1-r).prod(0))
    joint=np.sqrt(q.prod(0)).sum(-1)
    diff=abs((1-joint)-(1-avail)-np.sqrt(r.prod(0))*(1-cond))
    assert diff.max()<2.e-14
    c,t,j=[np.clip(np.prod(z[ids],axis=-1),0,1) for z in (cond,avail,joint)]
    return 1-c,1-t,1-j,1-j*.5,.5*(1+np.sqrt(1-j*j)),float(diff.max())

def chart(a,b):
    ss=a*a+b*b
    x,y,z=2*a/(1+ss),2*b/(1+ss),(ss-1)/(ss+1)
    err=max(np.max(abs(x*x+y*y+z*z-1)),np.max(abs(a-x/(1-z))),np.max(abs(b-y/(1-z))))
    assert err<2e-14 and np.all(np.sign(x-y)==np.sign(a-b))
    return x,y,z,float(err)

def passes(s):
    # Twice the number right, with one for ties, across 10,000 cases.
    nom=s[...,0,:]
    worst=s[...,:9,:].min(axis=-2)
    good=[]
    for j in (1,0):
        good.append(((nom-nom[...,j,None])>=200)&((worst-worst[...,j,None])>=200))
    return *good,good[0]&good[1]

def main():
    combos=np.array([arms(i) for i in range(10000)])
    assert np.unique(combos,axis=0).shape==(10000,5)
    assert len({family(i) for i in range(50)})==50
    summary=[]; byworld=[]; bymethod=[]; blocks=[]; files=[]
    h=hashlib.sha256()
    allscores=[]; errs=[0,0]; flags=[]
    for f in range(50):
        d=read(f)
        assert d.max()<=10000
        h.update(d.tobytes())
        files.append([block(f),hashlib.sha256(ledger(f).read_bytes()).hexdigest(),hashlib.sha256(d.tobytes()).hexdigest()])
        s=d.sum(axis=2,dtype=np.int32)
        for i,m in np.argwhere(abs(s[:,9]-10000)>600):
            flags.append([START+f*10000+i,METHODS[m],s[i,9,m]/200])
        allscores.append(s)
        a,b,k=family(f)
        _,_,q=tables(f)
        assert abs(q[0,0,0]-q[1,0,0])<1e-13 or k not in (0,2,4)
        c,t,j,lo,hi,e=geometry(q,combos)
        errs[0]=max(errs[0],e)
        errs[1]=max(errs[1],chart(s[:,:,3]/20000,s[:,:,1]/20000)[-1])
        for m,name in enumerate(METHODS):
            x=s[:,:,m]/200
            summary.append([block(f),SHORT[a],SHORT[b],FORMATS[k],name,x[:,0].mean(),x[:,:9].mean(),x[:,:9].min(1).mean(),
                            x[:,6].mean(),x[:,8].mean(),x[:,9].mean(),*[int(p[:,m].sum()) for p in passes(s)]])
        blocks.append([block(f),SHORT[a],SHORT[b],FORMATS[k],c.mean(),t.mean(),j.mean(),lo.mean(),hi.mean()])
    s=np.concatenate(allscores)
    assert s.shape==(500000,10,6)
    ok=passes(s)
    for group,mask in [('all',np.ones(500000,bool)),('report_pair',np.repeat([family(f)[1]==4 for f in range(50)],10000))]:
        for subset,idx in ([(group,mask)] if group=='all' else [(group,mask),('other_pairs',~mask)]):
            z=s[idx]
            for w,world in enumerate(WORLDS):
                g=z[:,w,3]-z[:,w,1]
                byworld.append([subset,world,len(z),*(z[:,w].mean(0)/200),g.mean()/200,(g>0).sum(),(g==0).sum(),(g<0).sum()])
    for m,name in enumerate(METHODS):
        x=s[:,:,m]/200
        bymethod.append([name,x[:,0].mean(),x[:,:9].mean(),x[:,:9].min(1).mean(),*[int(p[:,m].sum()) for p in ok],
                         x[:,9].mean(),x[:,9].min(),x[:,9].max(),(abs(s[:,9,m]-10000)>600).sum()])
    assert np.max(abs(s[:,9].mean(0)-10000))<=20
    save('families','IDs A B observation rule nominal mean9 mean_min9 reversed matched null pass_vs_cond pass_vs_ord pass_both',summary)
    save('geometry','IDs A B observation H2_content_if_all_answer H2_availability H2_joint mean_optimal_lower mean_optimal_upper',blocks)
    save('worlds','subset condition n '+' '.join(METHODS)+' joint_minus_cond_pp wins ties losses',byworld)
    save('methods','rule nominal mean9 mean_min9 pass_vs_cond pass_vs_ord pass_both null_mean null_min null_max null_flags',bymethod)
    save('checksums','IDs gzip_sha256 raw_sha256',files)
    save('flags','phase method accuracy_percent',flags)
    meta=dict(first=START,last=START+len(s)-1,experiments=len(s),families=50,cases_per_phase=100000,cases=len(s)*100000,
              observations=len(s)*500000,decisions=len(s)*600000,raw_sha256=h.hexdigest(),null_flags=len(flags),
              max_hellinger_error=errs[0],max_chart_error=errs[1],chart_checks=len(s)*10)
    (OUT/'audit.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(meta)
if __name__=='__main__': main()

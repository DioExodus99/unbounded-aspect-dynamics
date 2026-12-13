"""Re-score earlier vs later windows. Do not treat EEG time windows as people."""
from pathlib import Path
import numpy as np,pandas as pd,sys,hashlib
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
base=Path(__file__).resolve().parents[1]
d=pd.read_csv(sys.argv[1])
def feat(g):
    def f(place,time,chart=False):
        v=g[[place+'_'+time+'_'+x for x in ['slow','alpha']]].to_numpy()
        if not chart:return v
        r=(v*v).sum(1,keepdims=True)
        coord=np.hstack([2*v,r-1])/(1+r)
        assert np.allclose(coord[:,:2]/(1-coord[:,2:]),v)
        return coord
    eye=np.hstack([f('eye',t) for t in ('early','late')])
    def cortex(when,c=False):return np.hstack([f(k,when,c) for k in ('O1','C3')])
    late=cortex('late');early=cortex('early')
    return {'eye':eye,'late':np.hstack([eye,late]),'early':np.hstack([eye,early]),
     'both':np.hstack([eye,late,early]),'sphere_late':np.hstack([eye,cortex('late',True)]),
     'sphere_both':np.hstack([eye,cortex('late',True),cortex('early',True)])}
def evaluate(length,kind):
    g=d[d.length==length].copy()
    if kind=='impression':g=g[g.report!=2]
    g=g.reset_index(drop=True)
    y=(g.report==(2 if kind=='content' else 1)).astype(int).to_numpy()
    xs=feat(g);maps=['rate',*xs.keys()]
    for study in ['turku','oudiette']:
        sub=g.study.eq(study).to_numpy(); ids=np.unique(g.person[sub].to_numpy())
        group=g.person.to_numpy()
        for reg in ['within','transfer']:
            if reg=='within':
                splits=[(sub&(group!=i),sub&(group==i)) for i in ids]
            else:splits=[(~sub,sub)]
            pred=np.full((len(y),len(maps)),np.nan)
            if any(np.unique(y[tr]).size<2 for tr,te in splits):
                print('not estimable',length,kind,study,reg);continue
            for tr,te in splits:
                assert not np.any(tr&te)
                if reg=='within':assert set(group[tr]).isdisjoint(set(group[te]))
                _,idx,n=np.unique(group[tr],return_inverse=True,return_counts=True)
                w=tr.sum()/(len(n)*n[idx])
                pred[te,0]=(w@y[tr]+.5)/(w.sum()+1)
                for i,a in enumerate(xs.values(),start=1):
                    scaler=StandardScaler().fit(a[tr],sample_weight=w)
                    model=LogisticRegression(C=.1,solver='lbfgs',max_iter=500,tol=1e-10)
                    model.fit(scaler.transform(a[tr]),y[tr],sample_weight=w)
                    assert max(model.n_iter_)<500
                    pred[te,i]=model.predict_proba(scaler.transform(a[te]))[:,1]
            assert np.isfinite(pred[sub]).all() and np.isnan(pred[~sub]).all()
            # Scores are aggregated before intervals. Draw whole contributors, never windows.
            scores=np.stack([((pred[z]-y[z,None])**2).mean(0) for i in ids for z in [sub&(group==i)]])
            assert scores.shape==(len(ids),len(maps))
            seed=2300+length
            rng=np.random.default_rng(seed)
            draws=rng.integers(len(ids),size=(10000,len(ids)))
            for i,j in [(2,4),(3,4),(5,6),(4,6),(1,2),(0,1)]:
                gain=scores[:,i]-scores[:,j]
                delete=(gain.sum()-gain)/(len(ids)-1)
                yield [length,kind,study,reg,len(ids),sub.sum(),y[sub].sum(),len(set(group[sub&(y==0)])),maps[i],maps[j],scores[:,i].mean(),scores[:,j].mean(),gain.mean(),
                    *np.quantile(gain[draws].mean(1),[.025,.975]),min(delete),max(delete),sum(gain>1e-12),sum(gain< -1e-12)]
rows=[]
for l in (12,2,4,8):
    for what in ('content','impression'):rows.extend(evaluate(l,what))
out=pd.DataFrame(rows,columns='seconds endpoint archive validation contributors records positives people_with_zero_outcome baseline alternative baseline_brier alternative_brier gain q025 q975 deletion_min deletion_max people_helped people_hurt'.split())
out.to_csv(base/'results/recall_comparison.csv',index=False)
print(out[(out.seconds==12)&(out.baseline=='late')].iloc[:,[1,2,3,4,5,6,7,10,11,12,13,14]].round(6).to_string(index=False))

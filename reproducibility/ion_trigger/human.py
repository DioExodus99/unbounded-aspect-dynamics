"""Aggregate inputs bundled with UAD. No trial labels are inferred in the ring task."""
import hashlib
from itertools import combinations, product
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist

ROOT = Path(__file__).resolve().parents[2]
FILES = {
    'eeg_no_report/participant_means.tsv':'dce325d3feafee18b32a8ac23ea176cfb9c17418762b440224d0a3e59abc5d13',
    'eeg_no_report/n2_channels.tsv':'41558a721f6793f567de04075fc964c98fb69cdb94a122305464591344e6dcf5',
    'dream_probe/features.tsv.gz':'a5dfe7f4b3d9acfce4d661323dad480535833d0e9b2d3787ebe80f0cc8d6064c'
}


def read(i):
    f = list(FILES)[i]
    p = ROOT / 'results' / f
    assert hashlib.sha256(p.read_bytes()).hexdigest() == FILES[f]
    return pd.read_csv(p, sep='\t')


def waves():
    t = read(0).pivot(index=['id','task','delay_ms'],columns='component',values='uV')
    t = t[['P1','N2','P3b']].sort_index()
    s = read(1).set_index(['id','task','delay_ms']).sort_index()
    assert s.index.equals(t.index) and s.shape == (400,14)
    assert np.allclose(s.mean(axis=1),t.N2,atol=2e-6)
    return t,s


def dot(a,b):
    return (a*b).sum(axis=-1)


def projection(a,b):
    n = np.linalg.norm(a,axis=-1)
    assert np.all(n>1e-14)
    return np.divide(dot(a,b),n,out=np.zeros_like(n),where=n>1e-14)


def time_metrics(a,b):
    m = [projection(a[...,i],b[...,i]) for i in
         ([0],[1],[2],[0,1],[0,2],[1,2],[0,1,2])]
    z = np.zeros_like(m[0])
    return np.stack([(v,z) for v in m]+[(m[6],m[i]) for i in range(3)],axis=-1).transpose(1,2,3,0)


def space_metrics(a,b):
    am,bm = a.mean(-1),b.mean(-1)
    ac,bc = a-am[...,None],b-bm[...,None]
    full,shape,level = dot(a,b)/14, dot(ac,bc)/14, am*bm
    assert np.allclose(full,shape+level)
    z = np.zeros_like(full)
    # Removing one sensor also changes the mean of each remaining map.
    leave = (14*shape[...,None] - 14/13*ac*bc)/13
    lo,hi = leave.min(-1),leave.max(-1)
    aligned = (ac*bc>0).mean(-1)
    return np.stack([(full,z),(shape,z),(level,z),(shape,level),
                     (abs(shape),abs(level)),(lo,z),(hi,z),
                     (aligned,np.full_like(z,.5)),
                     ((bc**2).mean(-1),bm**2),((ac**2).mean(-1),am**2)],
                    axis=-1).transpose(1,2,3,0)


def eeg(branch):
    table = waves()[int(branch=='space')]
    score = time_metrics if branch=='time' else space_metrics
    tasks = dict(face='report',ring='no_report')
    for early,late in combinations([17,33,50,67,83],2):
        diff = {k: (table.xs((v,late),level=(1,2))-table.xs((v,early),level=(1,2))).values
                for k,v in tasks.items()}
        for src,dst,fold in product(tasks,tasks,['first15','other24']):
            x = diff[src]
            rows = np.array([np.arange(15) if fold=='first15' else
                             np.delete(np.arange(15,40),i) for i in range(25)])
            assert not (rows == np.arange(15,40)[:,None]).any()
            train = np.stack([x[ix].mean(1) for ix in (rows,rows[:,::2],rows[:,1::2])],1)
            test = np.broadcast_to(diff[dst][15:,None,:],train.shape)
            vals = score(train,test)
            assert vals.shape==(25,3,10,2)
            for pos,v in enumerate(vals,1):
                yield (early,late,src,dst,fold,pos),v


def distances(df, ch, summary, sphere):
    def take(win):
        p = df[[f'{ch}_{win}_slow',f'{ch}_{win}_alpha']].to_numpy()
        p = np.c_[p, 1-p.sum(axis=1)]
        assert p.min()>=0
        return np.sqrt(p) if sphere else p
    e,l = take('early'),take('late')
    v = dict(early=e,late=l,mean=(e+l)/2,change=l-e,both=np.c_[e,l])[summary]
    return cdist(v,v,'sqeuclidean')/(.25**2 * (v.shape[1]/3))


def dream_fold(df, outcome, summary, person, width, penalty, strength):
    y = df.report.to_numpy()
    if outcome=='forgotten':
        keep,target = y<2,y==1
    elif outcome=='detail':
        keep,target = y>0,y==2
    else:
        keep,target = y>=0,y>=(1 if outcome=='any' else 2)
    d = df[keep]
    y = target[keep].astype(float)
    ids, inv, counts = np.unique(d.person.to_numpy(),return_inverse=True,return_counts=True)
    mask = (inv[:,None]!=inv[None,:]).astype(float)
    if person=='person':
        # Total training weight equals the number of training records in each fold.
        mask *= (len(y)-counts[inv])[:,None]/((len(ids)-1)*counts[inv][None,:])
    prior = ((mask*y).sum(1)+.5)/(mask.sum(1)+1)
    stage = d.stage.to_numpy()
    base = mask*np.exp(-.5*penalty*(stage[:,None]!=stage[None,:]))
    eye = distances(d,'eye',summary,False)
    def kernel(z):
        return np.exp(-.5*z/width**2)
    def pred(w):
        return ((w*y).sum(1)+strength*prior)/(w.sum(1)+strength)
    def losses(p):
        return np.bincount(inv,(p-y)**2)/counts[0:len(ids)]
    a,b,c,e = [kernel(distances(d,ch,summary,sph)) for sph in (False,True)
               for ch in ('O1','C3')]
    trials = []
    for scale in (1,.5,2):
        w = base*kernel(scale*eye)
        p = [prior,pred(base),pred(w)] + [pred(w*q) for q in (a,b,a*b,c,e,c*e)]
        assert np.min(p)>=0 and np.max(p)<=1
        trials.append(np.stack([losses(u) for u in p],1))
    return np.array(trials),len(y),int(y.sum()),len(ids),len(set(inv[y==0])),len(set(inv[y==1]))


DPAIRS = [(2,0),(2,1),(3,2),(4,2),(5,2),(8,2),(8,5),(5,3),(5,4),(6,7)]


def dreams(anchors):
    f = read(2).dropna(subset=['report'])
    assert len(f)==368*5
    for cohort,length in product(['turku','oudiette'],[2,4,8,12,20]):
        df = f[(f.study==cohort)&(f.length==length)]
        for out,view,wt,width,(penalty,strength) in product(
            ['any','content','forgotten','detail'],['early','late','mean','change','both'],
            ['person','record'],[.25,.5,1,2,4],
            [(0,1),(0,4)] if cohort=='turku' else [(0,1),(1,1)]):
            z = cohort,length,out,view,wt,width,penalty,strength
            scores,*support = dream_fold(df,out,view,wt,width,penalty,strength)
            means = scores.mean(1)
            if (length==12 and view=='both' and wt=='person' and width==1 and
                    strength==1 and penalty==int(cohort=='oudiette')):
                anchors[(cohort,out)] = scores[0],support
            yield z, means[:,np.asarray(DPAIRS)]

"""Structural checks and independent recalculations of fixed examples."""
from pathlib import Path
from math import exp, log
import hashlib
import sys
import numpy as np
import pandas as pd
from questions import START,NAMES,QUESTIONS
from human import ROOT,read
from read import records,card

base = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT
results = base/'results/ion_trigger'
for line in (results/'SHA256SUMS').read_text().splitlines():
    digest,path = line.split()
    assert hashlib.sha256((base/path).read_bytes()).hexdigest()==digest

seen=set()
actual=START
for b,name in enumerate(NAMES):
    assert len({s[0].split()[0] for s in QUESTIONS[b]})==10
    for i,r in enumerate(records(b,results)):
        n = int(r['phase'])
        assert n==actual and int(r['q'])==i%10+1
        if i%10==0:
            parent=r
        if i%1000==0:
            page=(base/'phases'/f'{n:06}-{n+999:06}.md').read_text().splitlines()
            page=[s for s in page if s.startswith('| ') and s[2].isdigit()]
            assert len(page)==1000
        assert int(r['root'])==int(parent['phase']) and r['setting']==parent['setting']
        info=card(r,parent)
        question=info[3][6:]
        assert len(info)==10 and question not in seen
        seen.add(question)
        assert page[i%1000].startswith(f'| {n} | {question} |')
        actual+=1
    assert i==19999
    df=pd.read_csv(results/(name+'.tsv.gz'),sep='\t')
    x,y,z = (df[t].to_numpy() for t in 'XYZ')
    assert np.allclose(x*x+y*y+z*z,1,rtol=0,atol=1e-10)
    scale=np.where(df.unit.isin(['mV','kJ/mol','µV²']),10,1)
    assert np.allclose(x/(1-z)*scale,df.A,rtol=1e-7,atol=1e-9)
    assert np.allclose(y/(1-z)*scale,df.B,rtol=1e-7,atol=1e-9)
    for p in (['','alt_'] if b==3 else ['']):
        cols=[p+c for c in ['A','B','delta','stress1','stress2']]
        assert np.isfinite(df[cols].values).all()
        assert np.allclose(df[cols[0]]-df[cols[1]],df[cols[2]],atol=1e-8)
    if b==0:
        assert df[df.q==7].delta.abs().max()<1e-9 and (df[df.q==8].delta<0).all()
        wn=8.314462618*310.15*(3*log(145/155)+2*log(3.5/3.9))/1000
        assert abs(df.loc[df.phase==215232,'delta'].item()-wn)<1e-9
    if b==4:
        assert (df[df.q==3].delta>0).sum()==740
        for row in df[df.q==3].itertuples():
            a,r,t,length,gap=map(float,row.setting.split(','))
            u=0
            for _ in range(int(length)):
                u+= (1-r)*(a-u)
            assert int(u>=t-1e-12)==row.A
            for _ in range(int(gap)):
                u*=r
            assert int(u>=t-1e-12)==row.B
assert actual==305205 and len(seen)==100000

# Recompute the primary transfer directly from the archived tables.
df=read(0)
tab=df[df.component=='P1'].pivot(index='id',columns=['task','delay_ms'],values='uV')
def contrast(t,task):
    return (t[task,67]-t[task,33]).to_numpy()
assert contrast(tab,'report')[:15].mean()>0
assert (contrast(tab,'no_report')[15:]>0).sum()==23
s=read(1)
def space(task):
    a=s[s.task==task].drop(columns='task').set_index(['id','delay_ms'])
    return (a.xs(67,level=1)-a.xs(33,level=1)).to_numpy()
train=space('report')[:15].mean(0)
test=space('no_report')[15:]
assert (test@train>0).sum()==21
assert sum(np.cov(v,train)[0,1]>0 for v in test)==10

# Independent scalar predictions on the two main dream comparisons.
f=read(2).dropna(subset=['report'])
table=pd.read_csv(results/'reports.tsv',sep='\t')
for study in ['oudiette','turku']:
    data=f[(f.study==study)&(f.length==12)].copy()
    y=(data.report.to_numpy()>0).astype(int)
    people=data.person.to_numpy()
    ids,n=np.unique(people,return_counts=True)
    weights=1/data.groupby('person').person.transform('size').to_numpy()
    def block(name):
        xy=data[[name+'_'+w+'_'+v for w in ['early','late'] for v in ['slow','alpha']]].to_numpy()
        xy=xy.reshape(-1,2,2)
        return np.concatenate([xy,1-xy.sum(2,keepdims=True)],axis=-1)
    o,c,e=map(block,['O1','C3','eye'])
    stage=data.stage.to_numpy()
    def dist(v,j):
        return ((v-v[j])**2).sum((1,2))*8
    loss=[]
    for j in range(len(y)):
        w=weights*(people!=people[j])
        w=w/w.sum()*(w>0).sum()
        prior=(w@y+.5)/(w.sum()+1)
        context=dist(e,j)+(stage!=stage[j])
        def score(d):
            m=w*np.exp(-.5*d)
            return ((m@y+prior)/(1+m.sum())-y[j])**2
        loss.append([score(context),score(context+dist(o,j)+dist(c,j)),
                     score(context+dist(np.sqrt(o),j)+dist(np.sqrt(c),j))])
    scores=np.average(loss,weights=weights,axis=0)
    anchor=table[(table.cohort==study)&(table.endpoint=='any')].iloc[0]
    assert np.allclose(scores,[anchor.context,anchor.joint,anchor.sphere],rtol=0,atol=1e-10)
print('PASS. 100,000 numbered rows, prompts, gates, checks, charts, page order and fixed-case recomputations.')

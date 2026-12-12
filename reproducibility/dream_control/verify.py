"""Structural checks and independent recalculations of fixed examples."""
from pathlib import Path
from fractions import Fraction
import hashlib
import sys
import numpy as np
import pandas as pd
from questions import START,NAMES,QUESTIONS
from analysis import ROOT
from read import records,card

base = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT
results = base/'results/dream_control'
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
    scale=np.where(df.unit.eq('people'),10000,1)
    assert np.allclose(x/(1-z)*scale,df.A,rtol=1e-7,atol=1e-9)
    assert np.allclose(y/(1-z)*scale,df.B,rtol=1e-7,atol=1e-9)
    for p in ['']:
        cols=[p+c for c in ['A','B','delta','stress1','stress2']]
        assert np.isfinite(df[cols].values).all()
        assert np.allclose(df[cols[0]]-df[cols[1]],df[cols[2]],atol=1e-8)
    # Independent checks of every base pairing or governing identity.
    a=df.A.values.reshape(-1,10)
    c=df.B.values.reshape(-1,10)
    def near(x,y):
        assert np.allclose(x,y,atol=2e-9,rtol=2e-10)
    if b==0:
        near(a[:,0],a[:,2]+a[:,3])
        near(c[:,0],a[:,2]+c[:,3])
        near(a[:,2]+a[:,3]+c[:,3]+c[:,2],10715)
        assert np.all(a[:,2]>=a[:,1]) and np.all(a[:,2]<=c[:,1])
    if b==1:
        near(a[:,0]-c[:,0],a[:,4]-c[:,4])
        near(abs(a[:,0]-c[:,0]),a[:,5])
        assert np.all(a[:,7]<=2) and np.all(c[:,7]<=2)
        # Independent scalar check against the six printed differences.
        w=pd.read_csv(results/'weights.tsv',sep='\t').values[:,1:]
        assert len(np.unique(w,axis=0))==2000
        near(w.sum(1),1)
        near(w@np.array([-.23,1.41,-1.,-.02,.12,.18]),a[:,0]-c[:,0])
        assert (a[:,0]>c[:,0]).sum()==1189
        assert ((a[:,6]-c[:,6])*(a[:,7]-c[:,7])<0).sum()==313
    if b==2:
        for v in [a,c]:
            assert ((v[:,0]>=v[:,3]-1e-10)&(v[:,0]<=v[:,4]+1e-10)).all()
            near(v[:,4]-v[:,3],1-v[:,2])
        near(a[:,5],a[:,3])
        near(c[:,5],c[:,4])
        assert np.all(a[:,9]+c[:,9]<=1+1e-10)
    if b==3:
        near(a[:,0]+c[:,0]+a[:,2]+c[:,2],1)
        near(a[:,4]-c[:,4],a[:,5]+c[:,5])
        near(a[:,3]*a[:,1],a[:,0])
        near(a[:,7],1-c[:,0])
    if b==4:
        # Enumerate all four binary cells at BOTH extremes, verify no negative mass.
        for k in [a[:,1],c[:,1]]:
            cells=np.vstack([k,a[:,0]-k,c[:,0]-k,1-a[:,0]-c[:,0]+k])
            assert cells.min()>-1e-10
            near(cells.min(0),0)
        near(a[:,2]-a[:,3],a[:,0]-c[:,0])
        near(c[:,7]-a[:,7],2*(c[:,1]-a[:,1]))
assert actual==405205 and len(seen)==100000

def table(file):
    return pd.read_csv(results/(file+'.tsv'),sep='\t')

assert table('monthly').iloc[0].tolist()==[1537,1705,124,7349,10715]
assert table('timing_counts').query("day=='all'")[['included','usable','theme']].sum().tolist()==[647,485,48]
assert table('timing_counts').query("day=='all'").usable.tolist()==[109,91,93,98,94]
assert table('signals').iloc[0,1:5].to_list()==[29,5,28,96]
assert table('signals').iloc[1,1:5].to_list()==[8,3,8,74]
assert table('report_counts')[['negative','impression_only','detail','missing']].sum().to_list()==[10,22,337,11]
assert table('crossing').iloc[1,-3:].tolist()==[9,7,6]
assert Fraction('6.45')**2>Fraction(8*9,10-8)
assert Fraction('3.85')**2>Fraction(6*9,10-6)
near(table('scope').target_hits,.60)
near(table('scope').selectivity,[.5,0,.2])
print('PASS. All 100,000 questions, unique text, parent links, numerical checks, sphere inversion, branch identities and fixed examples.')

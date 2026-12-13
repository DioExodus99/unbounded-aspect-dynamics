"""History comparison on aggregated trajectory counts only."""
from pathlib import Path
import numpy as np, pandas as pd
base=Path(__file__).resolve().parents[1]
raw=pd.read_csv(base/'inputs'/'water_counts.csv')
patterns=[format(i,'03b') for i in range(8)]
g={(s,r):d.sort_values('anchor')[patterns].to_numpy().reshape(64,2,2,2) for (s,r),d in raw.groupby(['ion','region'])}
def fit(t):
    # indices: absent 50, absent 100, absent 200
    c=t.sum(axis=0);coarse=c.sum(axis=0)
    current=(.5+coarse[:,1])/(1+coarse.sum(1))
    temporal=(.5+c[:,:,1])/(1+c.sum(2))
    a=np.broadcast_to(current,(2,2))
    ordinary=(a+temporal)/2
    q=(np.arcsin(np.sqrt(a))+np.arcsin(np.sqrt(temporal)))/2
    geo=np.sin(q)**2
    # Independent normalized sum of the square-root probability vectors.
    u=(np.sqrt(a)+np.sqrt(temporal))**2
    w=(np.sqrt(1-a)+np.sqrt(1-temporal))**2
    np.testing.assert_allclose(geo,u/(u+w),atol=1e-13)
    return [a,ordinary,geo]
def score(t,f):
    losses=[]
    for pred in f:
        loss=(t*np.stack([pred*pred,(1-pred)**2],axis=2)).sum((1,2,3))/t.sum((1,2,3))
        losses.append(loss)
    return np.stack(losses,axis=1)
counts=[];scores=[]
for (s,r),t in g.items():
    assert t.shape==(64,2,2,2)
    b=t.sum(0)
    seen=b[:,:,0].sum()
    counts.append([s,r,b.sum(),seen,seen-b[0,0,0],b[1,1,0],b[1,0,0],b[0,1,0],(seen-b[0,0,0])/seen])
    for regime in ['later','transfer']:
        train=g['K' if s=='Na' else 'Na',r] if regime=='transfer' else t
        vals=score(t[32:],fit(train[:32]))
        for j,w in enumerate(np.split(vals,4)):
            b0,b1,b2=w.mean(0)
            scores.append([s,r,regime,j+1,b0,b1,b2,b0-b1,b0-b2,b1-b2])
a=pd.DataFrame(counts,columns='ion region starting_memberships present_at_200 temporarily_absent absent_at_both_intermediate absent_50_only absent_100_only temporary_fraction'.split())
q=pd.DataFrame(scores,columns='ion region training block recent ordinary sphere ordinary_gain sphere_gain sphere_vs_ordinary'.split())
a.to_csv(base/'results/water_return.csv',index=False)
q.to_csv(base/'results/water_prediction.csv',index=False)
print(a.to_string(index=False))
print(q.groupby(['ion','region','training']).ordinary_gain.agg(['mean','min','max']))

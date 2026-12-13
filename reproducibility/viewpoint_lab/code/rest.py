"""Synthetic design challenge only. No physical values or participant records."""
import csv
from pathlib import Path
import numpy as np
from scipy.stats import t
base=Path(__file__).resolve().parents[1]
w=np.array([[0,1,3,2],[1,2,0,3],[2,3,1,0],[3,0,2,1]])
# Pair a sequence with the row that reverses the sign of the contrast by position.
sign=np.array([1,-1,-1,1])
print('original signs',sign[w])
order=np.stack([w,np.roll(w,-2,axis=0)],axis=1)
assert np.array_equal(sign[order[:,0]],-sign[order[:,1]])
for s in (0,1):
    a=order[:,s]
    assert np.array_equal(np.sort(a,axis=0),np.repeat(np.arange(4)[:,None],4,axis=1))
    assert set(zip(a[:,:-1].ravel(),a[:,1:].ravel()))=={(i,j) for i in range(4) for j in range(4) if i!=j}
def write(n,rows):
    with (base/n).open('w',newline='') as f:
        r=csv.DictWriter(f,fieldnames=list(rows[0]));r.writeheader();r.writerows(rows)
rng=np.random.default_rng(743101)
codes=iter(rng.choice(np.arange(1200,9900),32,replace=False))
sch=[];form=[]
for g in range(4):
    for v in range(2):
        for slot,cell in enumerate(order[g,v]):
            rec=dict(sequence_group=g+1,visit=v+1,position=slot+1,blind_code=next(codes))
            sch.append(dict(**rec,condition='ABCD'[cell],prior=['neutral','salt'][cell//2],interval=['ordinary','longer'][cell%2],reference='fixed'))
            form.append(dict(study_id='',**rec,previous_end_s='',prior_start_s='',prior_end_s='',reference_start_s='',rating='',actual_volume='',volume_unit='',temperature_c='',baseline_returned='',deviation='',missing_reason=''))
write('templates/analyst_key.csv',sch);write('templates/blind_form.csv',form)
# Columns are visits and slots, not independent rows for inference.
def positive(x):
    return x.mean(1)>t.ppf(.975,x.shape[1]-1)*x.std(1,ddof=1)/np.sqrt(x.shape[1])
rows=[]
for N in [24,48]:
    o=np.tile(order,(N//4,1,1))
    prior=o>=2;wait=o%2;both=o==3;prev=np.zeros_like(prior)
    prev[:,:,1:]=prior[:,:,:-1]
    vec=sign[o]
    scenarios=['common_rest','response','rating_expectation','both_expectation','drift','near_ceiling','carryover']
    bag={k:[] for k in scenarios}
    for j in range(100):
        shape=(100,N,1,1)
        person=rng.normal(0,8,shape);slope=rng.normal(0,1,shape)
        y=50+person+np.arange(2)[:,None]*2+(-2+slope)*np.arange(4)+rng.normal(0,6,(100,N,2,4))-5*prior+3*wait
        u=rng.random((*y.shape,4));reference=None
        for name in scenarios:
            yr=y+4*both*(name in ['response','rating_expectation','both_expectation'])
            if name=='drift':yr=yr-3*np.arange(4)
            if name=='near_ceiling':yr=yr+48
            if name=='carryover':yr=yr+8*prev*both
            yr=yr.clip(0,100)
            pr=.65+.02*wait+.06*both*(name in ['response','both_expectation'])
            z=(u<pr[...,None]).mean(-1)
            marginal=(yr*((o==3).astype(int)-(o==2))).sum((2,3))/2
            d=(yr*vec).sum((2,3))/2;check=(z*vec).sum((2,3))/2
            if name=='response':reference=(d,check)
            if name=='both_expectation':assert np.array_equal(d,reference[0]) and np.array_equal(check,reference[1])
            bag[name].append(np.column_stack([marginal.mean(1),d.mean(1),check.mean(1),positive(marginal),positive(d),positive(check),positive(d)&positive(check)]))
    for name in scenarios:
        values=np.concatenate(bag[name])
        rows.append(dict(scenario=name,people=N,panels=len(values),**dict(zip(['after_salt_alone','rating_contrast','discrimination_contrast','positive_after_salt','positive_rating','positive_discrimination','positive_both'],values.mean(0))),sd_of_rating_contrast=values[:,1].std(ddof=1)))
write('results/rest_screen.csv',rows)
print('balanced schedule and paired mimic verified')

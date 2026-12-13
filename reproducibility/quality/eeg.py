"""Retrospective, known-target transfer check. Each unit is a participant contrast."""
from model import *
from scipy.stats import binomtest, fisher_exact
import pandas as pd
TASKS=['report','no_report']
def load():
    path=ROOT/'results/eeg_no_report/n2_channels.tsv'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='41558a721f6793f567de04075fc964c98fb69cdb94a122305464591344e6dcf5'
    data=pd.read_csv(path,sep='\t')
    assert len(data)==400 and not data.duplicated(['task','id','delay_ms']).any()
    out={}
    for task in TASKS:
        m=data[data.task==task].sort_values(['id','delay_ms'])
        assert np.array_equal(m.delay_ms.values,np.tile([17,33,50,67,83],40))
        val=m.iloc[:,3:].values.reshape(40,5,14)
        high_low=val[:,3:].mean(1)-val[:,:2].mean(1)
        out[task]=high_low-high_low.mean(1,keepdims=True)
    assert np.array_equal(*(data[data.task==t].id.unique() for t in TASKS))
    return out
def similarity(template,test):
    cos=(test@template)/(np.linalg.norm(template)*np.linalg.norm(test,axis=1))
    assert np.isfinite(cos).all() and np.all(cos!=0)
    return cos
def assess(train,test):
    z=np.array([similarity(np.delete(train,i,axis=0).mean(0),train[i:i+1])[0] for i in range(len(train))])
    threshold=np.median(abs(z))
    lower=abs(z)<=threshold
    misses=int((lower&(z<0)).sum())
    trigger=2*misses>lower.sum()
    cos=similarity(train.mean(0),test)
    assert np.allclose(cos,-similarity(train.mean(0),-test))
    low=abs(cos)<=threshold
    right=cos>0
    invert=low & trigger
    after=right^invert
    a=int((low&~right).sum());b=int(low.sum())
    c=int((~low&~right).sum());d=len(test)-b
    assert after.sum()-right.sum()==(2*a-b if trigger else 0)
    p=fisher_exact([[a,b-a],[c,d-c]]).pvalue if b and d else None
    return [threshold,int(lower.sum()),misses,int(trigger),b,a,d,c,int(right.sum()),int(after.sum()),int(after.sum()-right.sum()),2*a-b,p]
def main():
    data=load()
    old=pd.read_csv(ROOT/'results/fault_check/eeg.tsv',sep='\t')
    runs=[];rates=[];loo=[]
    for s in TASKS:
        for t in TASKS:
            tr=data[s][:15];te=data[t][15:]
            r=assess(tr,te)
            assert r[8]==old.query('training==@s and test==@t').baseline_right.item()
            runs.append([s,t,*r,*sphere(r[9]/25,r[8]/25)])
            for name,n,d in [('low_error',r[5],r[4]),('high_error',r[7],r[6]),('initial_right',r[8],25),('final_right',r[9],25)]:
                ci=binomtest(n,d).proportion_ci(.95,method='exact') if d else None
                rates.append([s,t,name,n,d,n/d if d else None,ci.low if ci else None,ci.high if ci else None])
            for i in range(15):loo.append([s,t,i+1,*assess(np.delete(tr,i,0),te)])
    fields='cutoff train_low train_low_errors flip test_low low_errors test_high high_errors baseline_right corrected_right net if_always_invert_low_net fisher_two_sided'
    write('eeg','training test '+fields+' X Y Z',runs)
    write('eeg_rates','training test outcome count denominator fraction lo95 hi95',rates)
    write('eeg_deletions','training test omitted_rank '+fields,loo)
    f=pd.DataFrame(loo,columns=('training test omitted_rank '+fields).split())
    write('eeg_sensitivity','training test training_sets_that_invert min_net max_net losses ties gains min_baseline max_baseline',
          [[s,t,g.flip.sum(),g.net.min(),g.net.max(),(g.net<0).sum(),(g.net==0).sum(),(g.net>0).sum(),g.baseline_right.min(),g.baseline_right.max()] for (s,t),g in f.groupby(['training','test'],sort=False)])
if __name__=='__main__':main()

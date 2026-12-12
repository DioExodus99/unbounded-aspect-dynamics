"""Recheck the earlier physical delay task for missed and false alarms."""
from model import *
from scipy.stats import binomtest
import pandas as pd
FEAT=['P1','N2','P3b']
TASKS=['report','no_report']
def load():
    src=ROOT/'results/eeg_no_report'
    a=src/'participant_means.tsv'
    m=src/'n2_channels.tsv'
    assert hashlib.sha256(a.read_bytes()).hexdigest()=='dce325d3feafee18b32a8ac23ea176cfb9c17418762b440224d0a3e59abc5d13'
    assert hashlib.sha256(m.read_bytes()).hexdigest()=='41558a721f6793f567de04075fc964c98fb69cdb94a122305464591344e6dcf5'
    amp=pd.read_csv(a,sep='\t').pivot(index=['task','id','delay_ms'],columns='component',values='uV').reset_index()
    maps=pd.read_csv(m,sep='\t')
    def contrast(df,cols):
        def avg(ds):return df[df.delay_ms.isin(ds)].groupby(['task','id'])[cols].mean()
        return avg([67,83])-avg([17,33])
    amp=contrast(amp,FEAT)
    spatial=contrast(maps,list(maps.columns)[3:])
    spatial=spatial.sub(spatial.mean(1),axis=0)
    assert amp.shape==(80,3) and spatial.shape==(80,14) and amp.index.equals(spatial.index)
    return {t:np.c_[amp.loc[t].values,spatial.loc[t].values] for t in TASKS}
def signals(train,test):
    u=train.mean(0)
    local=test[:,:3]*u[:3]
    spatial=test[:,3:]@u[3:]
    assert (local!=0).all() and (spatial!=0).all()
    g=(local>0)@np.array([1,2,4])
    return np.minimum(g,7-g),spatial>0
def assess(train,test):
    # Learn the error pattern from other people's predictions within training.
    n=len(train)
    items=[signals(np.delete(train,i,0),train[i:i+1]) for i in range(n)]
    group=np.concatenate([k for k,v in items])
    right=np.concatenate([v for k,v in items])
    total=np.bincount(group,minlength=4)
    hits=np.bincount(group[right],minlength=4)
    trigger=2*hits<total
    g,ok=signals(train,test)
    flag=trigger[g]
    assert all(np.array_equal(v,s) for v,s in zip(signals(train,-test),(g,~ok)))
    tp=int((flag&~ok).sum());fp=int((flag&ok).sum())
    fn=int((~flag&~ok).sum());tn=int((~flag&ok).sum())
    original=int(ok.sum())
    corrected=int((ok^flag).sum())
    assert corrected-original==tp-fp
    return [original,tp,fp,fn,tn,corrected,tn+.5*(tp+fp),tn+fn,int((total[g]==0).sum())],[
        [k,total[k],hits[k],trigger[k],int((g==k).sum()),int(ok[g==k].sum())] for k in range(4)]
def main():
    data=load()
    archived=pd.read_csv(ROOT/'results/orientation/eeg_exploratory.tsv',sep='\t')
    rows=[];deletions=[];sensitivity=[];ampl=[]
    for s in TASKS:
        train=data[s][:15]
        for t in TASKS:
            test=data[t][15:]
            result,patterns=assess(train,test)
            assert archived.query('training==@s and test==@t').iloc[:,2:].values.tolist()==patterns
            baseline,tp,fp,fn,tn,corrected,abstain,coverage,unseen=result
            x,y,z,_=chart(corrected/25,baseline/25)
            rows.append([s,t,25,*result,x,y,z])
            for label,num,den in [('error_detection',tp,tp+fn),('false_alarm',fp,fp+tn),('alarm_precision',tp,tp+fp)]:
                ci=binomtest(num,den).proportion_ci(.95) if den else None
                sensitivity.append([s,t,label,num,den,num/den if den else None,ci.low if ci else None,ci.high if ci else None])
            gains=[];alarm=[]
            for h in range(15):
                r,_=assess(np.delete(train,h,0),test)
                gains.append(r[1]-r[2]);alarm.append(r[1]+r[2])
            deletions.append([s,t,min(gains),max(gains),sum(g<0 for g in gains),sum(g==0 for g in gains),
                              sum(g>0 for g in gains),min(alarm),max(alarm)])
    write('eeg','training test n baseline_right true_alarm false_alarm missed_error correct_silence corrected_right defer_credit defer_decided unseen X Y Z',rows)
    write('eeg_rates','training test statistic count denominator fraction low high',sensitivity)
    write('eeg_stability','training test min_net max_net losses ties gains min_alerts max_alerts',deletions)
if __name__=='__main__':main()

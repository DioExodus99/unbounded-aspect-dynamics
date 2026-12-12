"""Retrospective physical-delay ordering on previously archived condition means."""
from model import *
from scipy.stats import binomtest
from itertools import combinations
source=ROOT/'results/eeg_no_report'
features=['P1','N2','P3b']
tasks=['report','no_report']
def load():
    means=source/'participant_means.tsv'
    maps=source/'n2_channels.tsv'
    assert hashlib.sha256(means.read_bytes()).hexdigest()=='dce325d3feafee18b32a8ac23ea176cfb9c17418762b440224d0a3e59abc5d13'
    assert hashlib.sha256(maps.read_bytes()).hexdigest()=='41558a721f6793f567de04075fc964c98fb69cdb94a122305464591344e6dcf5'
    with means.open() as fh:m=list(csv.DictReader(fh,delimiter='\t'))
    with maps.open() as fh:v=list(csv.DictReader(fh,delimiter='\t'))
    ids=sorted({int(x['id']) for x in m})
    assert len(ids)==40 and len(v)==400 and len(m)==1200
    table={(int(x['id']),x['task'],int(x['delay_ms']),x['component']):float(x['uV']) for x in m}
    vectors={(int(x['id']),x['task'],int(x['delay_ms'])):np.array([float(z) for z in list(x.values())[3:]]) for x in v}
    res=[]
    for task in tasks:
        rows=[]
        for i in ids:
            def row(d):return np.r_[[table[i,task,d,j] for j in features],vectors[i,task,d]]
            y=(row(67)+row(83)-row(17)-row(33))/2
            y[3:]-=y[3:].mean()
            rows.append(y)
        res.append(rows)
    return np.array(res)
def predict(train,test):
    template=train.mean(0)
    pred=np.column_stack([np.sign(test[:,:3]*template[:3]),np.sign(test[:,3:]@template[3:])])
    assert abs(pred).min()==1
    return pred.astype(int),template
def category(x):
    bits=(x[:,:3]>0)@np.array([1,2,4])
    return np.minimum(bits,7-bits)
def exploratory(train,test):
    # Calibrate direction on other training people for each of the 15 internal cases.
    x=np.stack([predict(np.delete(train,i,0),train[i:i+1])[0][0] for i in range(15)])
    g=category(x)
    pred,_=predict(train,test)
    group=category(pred)
    flag=np.array([x[g==k,3].sum()<0 for k in range(4)])
    corrected=pred[:,3]*np.where(flag[group],-1,1)
    return corrected,[[k,int(sum(g==k)),int(sum((g==k)&(x[:,3]>0))),bool(flag[k]),int(sum(group==k)),int(sum((group==k)&(pred[:,3]>0)))] for k in range(4)]
def main():
    X=load()
    rng=np.random.default_rng(6005204)
    bootstrap=rng.integers(0,25,(50000,25))
    rows=[];gaps=[];joint=[];explore=[];trainrows=[]
    for target,t in enumerate(tasks):
        bundles=[]
        for j,s in enumerate(tasks):
            train=X[j,:15]
            test=X[target,15:]
            pred,u=predict(train,test)
            correct,cells=exploratory(train,test)
            explore.extend([[s,t,*row] for row in cells])
            full=np.column_stack([pred,np.sign(pred[:,:3].sum(1)),correct])
            # Reversing an unknown ordering reverses all votes, including the correction.
            minus,_=predict(train,-test)
            assert np.array_equal(minus,-pred)
            assert np.array_equal(category(pred),category(minus))
            pos=(full>0).astype(int)
            bundles.append(pos)
            labels=features+['N2 map','majority','pattern correction']
            for k,label in enumerate(labels):
                n=int(pos[:,k].sum())
                ci=binomtest(n,25).proportion_ci(.95)
                rows.append([s,t,label,n,25,n/25,ci.low,ci.high,25-n])
            for a,b in combinations(range(5),2):
                joint.append([s,t,labels[a],labels[b],int(np.sum((pos[:,a]==0)&(pos[:,b]==0))),
                              (1-pos[:,a].mean())*(1-pos[:,b].mean())*25])
            if j==target:
                trainrows.append([s,*u[:3],float(np.linalg.norm(u[3:]))])
        for k,label in enumerate(labels):
            a,b=[z[:,k] for z in bundles] # report source and ring source
            delta=b-a
            q=np.quantile(delta[bootstrap].mean(1),[.025,.975])
            x,y,z,_=chart(b.mean(),a.mean())
            gaps.append([t,label,a.sum(),b.sum(),(delta>0).sum(),(delta<0).sum(),delta.mean(),*q,x,y,z])
    write('eeg','training test feature correct n fraction low high reversed_order',rows)
    write('eeg_paired','test feature report_fit ring_fit gain_people loss_people ring_minus_report low high X Y Z',gaps)
    write('eeg_errors','training test left right both_errors independence_expected',joint)
    write('eeg_training','task P1_uV N2_uV P3b_uV N2_map_norm_uV',trainrows)
    write('eeg_exploratory','training test pattern train_n train_map_right invert test_n test_map_right',explore)
if __name__=='__main__':main()

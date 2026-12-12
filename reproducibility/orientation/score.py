"""All designs, eight rules, full expectations and Monte Carlo checks."""
from model import *
import sys
def main(src):
    raw=np.memmap(src,mode='r',dtype='<u2',shape=(SIZE,10,16))
    assert Path(src).stat().st_size==320*SIZE
    digest=hashlib.sha256()
    sums=np.zeros((51,4,10,8))
    low=np.zeros((51,2,2,8))
    ledger(0).parent.mkdir(exist_ok=True,parents=True)
    audit=[]; flags=[]; compare=[]; picked=[]; summaries=[]; family_methods=[]
    alerts=np.zeros(8,dtype=int)
    worst_error=0; sphere=0; maxcov=0
    milestones=set([j*1000000-FIRST for j in range(2,7)]+[SIZE-1])
    for f in range(50):
        pair=[CHANNELS[k] for k in PAIRS[f//5]]
        name=block(f)
        data=raw[f*100000:(f+1)*100000]
        digest.update(data)
        score=np.empty((100000,10,8))
        cover=np.empty_like(score)
        observed=np.empty_like(score)
        used=np.empty_like(score)
        primary=np.empty((100000,len(FIELDS)),dtype='<u2')
        for j in range(0,100000,5000):
            ids=np.arange(j,j+5000)
            w=profiles(f,ids)
            votes=decisions(w[:,0])
            e,c=metrics(w,votes)
            hits,cov=decode(data[j:j+5000],votes)
            score[j:j+5000]=e; cover[j:j+5000]=c
            observed[j:j+5000]=hits/20000; used[j:j+5000]=cov/10000
            primary[j:j+5000]=encode(hits,cov)
            for ix,m in np.argwhere(abs(hits[:,9]-10000)>600):
                flags.append([FIRST+100000*f+j+ix,RULES[m],int(hits[ix,9,m])])
                alerts[m]+=1
        ledger(f).write_bytes(gzip.compress(primary.tobytes(),compresslevel=4,mtime=0))
        assert np.array_equal(stored(f),primary)
        audit.append([name,hashlib.sha256(data).hexdigest(),hashlib.sha256(primary).hexdigest(),hashlib.sha256(ledger(f).read_bytes()).hexdigest()])
        for m,x in enumerate((score,cover,observed,used)):sums[f,m]=x.sum(axis=0)
        for t,x in enumerate((score,observed)):
            low[f,t,0]=np.minimum(x[:,0],x[:,6]).sum(0)
            low[f,t,1]=x[:,:9].min(1).sum(0)
            sphere=max(sphere,chart(x[:,:,6],x[:,:,0])[3])
        worst_error=max(worst_error,float(abs(score-observed).max()))
        maxcov=max(maxcov,float(abs(cover-used).max()))
        gain,ok=passes(score,cover)
        minpair=np.minimum(score[:,0],score[:,6])
        for mid in [0,5]:
            delta=minpair[:,6]-minpair[:,mid]
            compare.append([name,RULES[mid],delta.mean(),(delta>EPS).sum(),(abs(delta)<=EPS).sum(),
                (delta< -EPS).sum(),(delta>=.01-EPS).sum()])
        for m,rule in enumerate(RULES):
            family_methods.append([name,rule,score[:,0,m].mean(),minpair[:,m].mean(),score[:,:9,m].min(1).mean(),
                cover[:,0,m].mean(),observed[:,0,m].mean(),observed[:,6,m].mean(),observed[:,9,m].mean()])
        diff=score[:,:,6]-score[:,:,0]
        yes=diff[:,0]>EPS
        assert np.all(diff[:,0]>=-EPS)
        if PAIRS[f//5] in ((0,4),(1,2),(1,3),(2,3)):assert not yes.any()
        assert np.all(diff[:,1]<=EPS)
        summaries.append([name,*pair,(1+f%5)/16,yes.sum(),(gain>=.01-EPS).sum(),ok.sum(),
             (diff[:,1]<-EPS).sum(),(diff[:,4]>EPS).sum(),(diff[:,4]<-EPS).sum(),(diff[:,7]<-EPS).sum(),
             diff[:,0].mean(),diff[:,1].mean(),diff[:,4].mean(),diff[:,7].mean(),
             int((yes&(diff[:,1]<-EPS)).sum()),int((yes&(diff[:,4]<-EPS)).sum()),
             int((ok&(diff[:,1]<-EPS)).sum()),int((ok&(diff[:,4]<-EPS)).sum())])
        for index in sorted({f*100000}|{k for k in milestones if k//100000==f}):
            ix=index%100000
            for w,world in enumerate(WORLDS):
                for m,method in enumerate(RULES):
                    picked.append([FIRST+index,world,method,score[ix,w,m],observed[ix,w,m],cover[ix,w,m],used[ix,w,m]])
        print('scored',(f+1)*100000,flush=True)
    sums[-1]=sums[:-1].sum(0)
    low[-1]=low[:-1].sum(0)
    z=sums[-1]/SIZE
    assert abs(z[2,9]-.5).max()<=.001
    worlddata=[];methoddata=[]
    for t,(y,c) in enumerate([(z[0],z[1]),(z[2],z[3])]):
        kind=['exact','sample'][t]
        for m,rule in enumerate(RULES):
            methoddata.append([kind,rule,y[0,m],y[6,m],low[-1,t,0,m]/SIZE,y[:9,m].mean(),
                              low[-1,t,1,m]/SIZE,c[0,m],y[9,m]])
            for k,world in enumerate(WORLDS):
                rate=c[k,m]
                worlddata.append([kind,rule,world,y[k,m],rate,.5+(y[k,m]-.5)/rate if rate>EPS else None])
    write('worlds','source rule condition accuracy coverage accuracy_decided',worlddata)
    write('methods','source rule original reversed_local mean_worse_of_two mean_nine mean_worst_nine original_coverage null',methoddata)
    write('paired','phases benchmark gain wins ties losses one_point',compare)
    write('families','phases first second rate wins one_point_both candidates lost_without_pair wins_copies losses_copies losses_weakened mean_gain mean_gain_unpaired mean_gain_copies mean_gain_weakened winners_lost_unpaired winners_lost_copied candidates_lost_unpaired candidates_lost_copied',summaries)
    write('by_rule','phases rule original worse_two worst_nine coverage sample_original sample_reversal sample_null',family_methods)
    write('examples','phase condition rule exact observed coverage observed_coverage',picked)
    write('null_flags','phase rule twice_correct_plus_ties',flags)
    write('checksums','phases hist_sha256 primary_sha256 gzip_sha256',audit)
    info=dict(start=FIRST,end=LAST,designs=SIZE,cases=SIZE*100000,readings_represented=SIZE*500000,
              method_evaluations=SIZE*800000,categorical_cells=SIZE*160,fields=FIELDS,
              full_sha256=digest.hexdigest(),peak_score_error=worst_error,peak_coverage_error=maxcov,
              max_chart_error=sphere,max_overall_null_departure=float(abs(z[2,9]-.5).max()),
              null_flags_by_method=dict(zip(RULES,alerts.tolist())),null_flags=len(flags))
    (OUT/'audit.json').write_text(json.dumps(info,indent=2)+'\n')
    print(info)
if __name__=='__main__':main(sys.argv[1])

"""Stream the first run into compact scores and aggregate tables without selecting winners."""
from model import *
import sys,time
MILESTONES=[10000000,20000000,30000000,LAST]
def main(path):
    begin=time.monotonic()
    root=Path(path)
    sha=hashlib.sha256()
    summaries=[]; pairs=[]; detail=[]; examples=[]; checks=[];flags=[]
    overall=np.zeros((6,4,10,8));low=np.zeros((6,2,8))
    max_score=max_cov=err=0
    ledger(0).parent.mkdir(exist_ok=True,parents=True)
    for f in range(50):
        filename=root/f'{f:02}.bin'
        while not filename.exists():
            time.sleep(2)
        assert filename.stat().st_size==192000000
        raw=np.memmap(filename,mode='r',dtype='<u2',shape=(600000,10,16))
        sha.update(raw)
        zhash=hashlib.sha256(raw).hexdigest()
        pair=[CHANNELS[k] for k in PAIRS[f//5]]
        archive=np.empty((600000,len(COLUMNS)),'<i2')
        for h,(sens,fp) in enumerate(MON):
            totals=np.zeros((4,10,8));mins=np.zeros((2,8));stats=np.zeros((2,16),dtype=np.int64)
            relative=np.zeros((2,3,5))
            lo=FIRST+f*600000+h*100000
            chosen=([lo] if h==0 else [])+[m for m in MILESTONES if lo<=m<lo+100000]
            for j in range(0,100000,5000):
                i=h*100000+j
                q,v,e,c=solve(f,np.arange(i,i+5000))
                y,a=sampled(raw[i:i+5000],v)
                archive[i:i+5000]=pack(y)
                obs=y/20000; used=a/10000
                for k,x in enumerate((e,c,obs,used)):totals[k]+=x.sum(0)
                for k,x in enumerate((e,obs)):
                    mins[k]+=x[:,:9].min(1).sum(0)
                    err=max(err,chart(x[:,:,5],x[:,:,1])[-1])
                max_score=max(max_score,abs(e-obs).max())
                max_cov=max(max_cov,abs(c-used).max())
                for ix,m in np.argwhere(abs(y[:,9]-10000)>600):
                    flags.append([lo+j+ix,RULES[m],int(y[ix,9,m])])
                for t,m in enumerate([5,6]):
                    ok,strong=classify(e,c,m)
                    d=e[:,:,m]-e[:,:,0]
                    g=e[:,0,m]-e[:,0,1]
                    win=g>EPS
                    stats[t]+=np.array([win.sum(),(abs(g)<=EPS).sum(),(g< -EPS).sum(),(g>=.01-EPS).sum(),
                        (d[:,0]>EPS).sum(),(d[:,1]<-EPS).sum(),(d[:,2]<-EPS).sum(),(d[:,3]<-EPS).sum(),
                        ok.sum(),strong.sum(),(ok&(d[:,6]<-EPS)).sum(),(ok&(d[:,5]<-EPS)).sum(),
                        (c[:,0,m]<.9-EPS).sum(),(ok&(d[:,4]<-EPS)).sum(),(ok&(d[:,7]<-EPS)).sum(),
                        (ok&(d[:,6]>=-EPS)&(d[:,3]>=-EPS)).sum()])
                    for r,other in enumerate([0,1,2]):
                        b=e[:,0,m]-e[:,0,other]
                        relative[t,r]+=np.array([b.sum(),(b>EPS).sum(),(abs(b)<=EPS).sum(),(b< -EPS).sum(),(b>=.01-EPS).sum()])
                # Nominal correctness mass per disagreement pattern, before vs after observing flag.
                nominal=q[:,0].reshape(-1,2,2,4)
                diff=nominal[:,:,1]-nominal[:,:,0]
                # Before and after accuracies use the larger class mass for each observed group.
                gain=(np.abs(diff).sum(1)-np.abs(diff.sum(1)))/2
                assert np.all(gain.sum(1)==e[:,0,5]-e[:,0,1])
                # No false alarms does not force an unflagged joint decision to keep.
                # Under no event, each interference has a known expected cost.
                if fp==0:assert np.all(e[:,1,6]==e[:,1,0])
                harm=((1-v[:,:,5])/2)
                for world in (1,3):
                    cells=q[:,world].reshape(-1,2,2,4).sum(2).reshape(-1,8)
                    cost=(cells*harm).sum(1)*(2*e[:,world,0]-1)
                    assert np.max(abs(cost-(e[:,world,0]-e[:,world,5])))<EPS
                assert not np.any(classify(e,c,5)[1])
                for n in chosen:
                    if lo+j<=n<lo+j+5000:
                        ix=n-lo-j
                        for w,label in enumerate(WORLDS):
                            for m,rule in enumerate(RULES):
                                examples.append([n,label,rule,e[ix,w,m],obs[ix,w,m],c[ix,w,m],used[ix,w,m]])
            overall[h]+=totals;low[h]+=mins
            for t,m in enumerate([5,6]):
                summaries.append([lo,lo+99999,*pair,(1+f%5)/16,sens,fp,RULES[m],*stats[t].tolist()])
                for r,other in enumerate([0,1,2]):
                    x=relative[t,r]
                    pairs.append([lo,RULES[m],RULES[other],x[0]/100000,*x[1:].astype(int)])
            for m,rule in enumerate(RULES):
                detail.append([lo,rule,totals[0,0,m]/100000,totals[2,0,m]/100000,
                     totals[1,0,m]/100000,mins[0,m]/100000,totals[0,1,m]/100000,totals[0,2,m]/100000,
                     totals[0,3,m]/100000,totals[0,6,m]/100000,totals[2,9,m]/100000])
        for offset in range(2):
            b=2*f+offset
            data=archive[offset*300000:(offset+1)*300000]
            ledger(b).write_bytes(gzip.compress(data.tobytes(),compresslevel=4,mtime=0))
            assert np.array_equal(read(b),data)
            checks.append([sub(b),block(f),zhash,hashlib.sha256(data).hexdigest(),hashlib.sha256(ledger(b).read_bytes()).hexdigest()])
        del raw
        print('scored',(f+1)*600000,'designs',round(time.monotonic()-begin,2),'s',flush=True)
    whole=overall.sum(0)/SIZE
    assert abs(whole[2,9]-.5).max()<=.001
    methods=[]; worlds=[]
    for h in range(7):
        index=h if h<6 else 'all'
        z=overall[h]/5000000 if h<6 else whole
        g=low[h]/5000000 if h<6 else low.sum(0)/SIZE
        for k,model in enumerate(['exact','sample']):
            acc=z[2*k];cov=z[2*k+1]
            for m,rule in enumerate(RULES):
                methods.append([index,model,rule,acc[0,m],acc[1,m],acc[2,m],acc[3,m],acc[6,m],acc[:9,m].mean(),
                                g[k,m],cov[0,m],acc[9,m]])
                for w,label in enumerate(WORLDS):
                    v=cov[w,m]
                    worlds.append([index,model,rule,label,acc[w,m],v,.5+(acc[w,m]-.5)/v if v>EPS else None])
    write('methods','monitor source rule nominal absent rare absent_extra_false wrong_pair mean9 mean_min9 coverage null',methods)
    write('worlds','monitor source rule world accuracy coverage decided_accuracy',worlds)
    write('groups','first last left right rate sensitivity false_rate rule wins_pattern ties_pattern losses_pattern point_pattern wins_separate loss_absent loss_rare loss_absent_extra pass survives_extra pass_loss_wrong_pair pass_loss_blind low_coverage pass_loss_half_sensitivity pass_loss_more_false pass_survives_extra_and_wrong_pair',summaries)
    write('comparisons','first rule benchmark mean_diff wins ties losses gain_one_point',pairs)
    write('by_rule','first rule nominal sampled coverage min9 absent rare absent_extra wrong_pair sampled_null',detail)
    write('examples','id condition rule accuracy observed coverage observed_coverage',examples)
    write('checksums','ledger block block_sha256 raw_ledger_sha256 gzip_sha256',checks)
    write('null_flags','id rule twice_correct_plus_ties',flags)
    meta=dict(first=FIRST,last=LAST,designs=SIZE,cases=SIZE*100000,model_case_scores=SIZE*800000,
        categories=SIZE*160,block_count=50,columns=COLUMNS,sha256=sha.hexdigest(),largest_accuracy_error=float(max_score),
        largest_coverage_error=float(max_cov),max_chart_error=float(err),max_overall_null_gap=float(abs(whole[2,9]-.5).max()),
        null_flags=len(flags))
    (OUT/'audit.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(meta)
if __name__=='__main__':main(sys.argv[1])

"""Exact expectations for every design and measured Monte Carlo performance."""
from run import *
from human import write
import json

def decode(d):
    d=d.astype(np.int32)
    right=d[...,0]; decided=d[...,1]
    assert np.all((decided<=5000)&(abs(right-5000)<=decided)&((right-5000+decided)%2==0))
    return right.sum(2)/20000.,decided.sum(2)/10000.

def given(x,c):
    return np.where(c>EPS,.5+(x-.5)/np.maximum(c,EPS),np.nan)

def main():
    e=np.empty((100000,10,8))
    cov=np.empty_like(e)
    s=np.empty_like(e)
    used=np.empty_like(e)
    hash0=hashlib.sha256()
    blocks=[];flags=[]
    for b in range(20):
        z=read(b)
        hash0.update(z.tobytes())
        blocks.append([block(b),hashlib.sha256(z.tobytes()).hexdigest(),hashlib.sha256(ledger(b).read_bytes()).hexdigest()])
        loc=slice(b*5000,(b+1)*5000)
        s[loc],used[loc]=decode(z)
        for j in range(b*5000,(b+1)*5000,500):
            p,r,a,c=experiment(j//10000,np.arange(j,j+500)%10000)
            e[j:j+500]=a
            cov[j:j+500]=c
            assert np.all(a[:,0,5]+EPS>=a[:,0].max(1))
            # Sum the optimal correctness of an oracle told the direction.
            best=.5*p[:,5].max(1).sum(1)
            assert np.max(abs(best-a[:,5,2]))<EPS
    err=chart(e[:,:,5],e[:,:,6])[-1]
    err_s=chart(s[:,:,5],s[:,:,6])[-1]
    for i,m in np.argwhere(abs(s[:,9]-.5)>.03+EPS):
        flags.append([FIRST+i,RULES[m],s[i,9,m]])
    assert abs(s[:,9].mean(0)-.5).max()<=.001
    assert np.all(abs(s[:,:,5]-s[:,:,6])<=.5*(1-used[:,:,6])+EPS)
    summary=[];world=[];blocks2=[];anchors=[];cmp=[]
    for m,rule in enumerate(RULES):
        for label,y,c in [('exact',e,cov),('sample',s,used)]:
            z=y[:,:,m]
            summary.append([rule,label,z[:,0].mean(),z[:,:5].min(1).mean(),z[:,:9].mean(1).mean(),
                z[:,:9].min(1).mean(),z[:,9].mean(),c[:,0,m].mean(),c[:,5,m].mean()])
            for k,w in enumerate(WORLDS):
                ci=c[:,k,m].mean()
                world.append([w,rule,label,z[:,k].mean(),ci,given(z[:,k].mean(),ci).item() if ci>EPS else None])
        for k,w in enumerate(WORLDS):
            gap=e[:,k,5]-e[:,k,m]
            cmp.append([w,rule,gap.mean(),int((gap>EPS).sum()),int((abs(gap)<=EPS).sum()),int((gap< -EPS).sum())])
    tests={j:criteria(e,cov,j) for j in [5,1]}
    theta=bounds(e)
    for f in range(11):
        subset=slice(f*10000,(f+1)*10000) if f<10 else slice(None)
        a=e[subset];c=cov[subset];t=theta[subset]
        row=[name(f),*[CHANNEL[j] for j in PAIRS[f]]] if f<10 else ['all','all','all']
        blocks2.append(row+[len(a),tests[5][subset].sum(),tests[1][subset].sum(),
            (tests[5]&tests[1])[subset].sum(),a[:,0,5].mean(),a[:,0,6].mean(),c[:,0,6].mean(),
            a[:,5,2].mean(),a[:,8,2].mean(),np.isnan(t).sum(),np.nanmin(t),np.nanmedian(t),np.nanmax(t)])
    for i in sorted(set(list(range(0,100000,10000))+[1000000-FIRST,99999])):
        for k in range(10):
            for m,rule in enumerate(RULES):
                anchors.append([FIRST+i,WORLDS[k],rule,e[i,k,m],s[i,k,m],cov[i,k,m],used[i,k,m]])
    write('examples','phase world rule exact sample exact_coverage sample_coverage',anchors)
    write('checksums','ids raw_sha256 compressed_sha256',blocks)
    write('methods','rule source nominal mean_min5 mean9 mean_min9 null nominal_coverage silent_coverage',summary)
    write('conditions','world rule source accuracy coverage accuracy_when_decided',world)
    write('paired','world rival joint_minus_rival wins ties losses',cmp)
    write('families','ids channel1 channel2 n pass_joint pass_reports pass_both nominal_joint nominal_agreement coverage_agreement silent_passive reversed_silent_passive impossible_orientation_target minimum_required median_required maximum_required',blocks2)
    write('flags','phase rule null_accuracy',flags)
    metrics={'start':FIRST,'end':LAST,'experiments':len(e),'cases':len(e)*100000,'readings':len(e)*500000,
        'decisions':len(e)*800000,'design_world_truth_outcomes':int(len(e)*10*2*72),
        'raw_sha256':hash0.hexdigest(),'flags':len(flags),'max_abs_null_mean_error':float(abs(s[:,9].mean(0)-.5).max()),
        'max_abs_sample_score_error':float(abs(s-e).max()),'max_abs_sample_coverage_error':float(abs(used-cov).max()),
        'chart_recovery_error':max(err,err_s),'max_exact_swap_error':float(abs(e[:,5]+e[:,8]-1).max()),
        'mean_known_direction':float(e[:,5,2].mean()),'mean_direction_reversed':float(e[:,8,2].mean()),
        'both_thresholds':int((tests[1]&tests[5]).sum()),'max_observed_no_report_agreement_coverage':float(used[:,5:9,6].max())}
    (OUT/'audit.json').write_text(json.dumps(metrics,indent=2)+'\n')
    print(metrics)
    print(blocks2[-1])
if __name__=='__main__':main()

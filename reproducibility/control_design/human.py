"""Secondary stage-label check. No identifying rows are written."""
from analysis import *

def main():
    src=ROOT/'results/dream_probe/inventory.tsv'
    assert hashlib.sha256(src.read_bytes()).hexdigest()=='b3edf7a90c43110bc8c37ecb332846b8774c7aa0325ca9cceebc648bd73baf74'
    with src.open() as fh:
        data=[(int(r['person']),int(r['stage'])//2,3 if r['report']=='NA' else int(r['report']))
              for r in csv.DictReader(fh,delimiter='\t') if r['study']=='oudiette' and r['stage'] in ('0','2')]
    out=[]; details=[]
    for k in (4,3):
        counts=[]
        for person in sorted(set(x[0] for x in data)):
            d=np.zeros((2,k),int)
            for pid,y,b in data:
                if pid==person and b<k: d[y,b]+=1
            if d.sum(1).min(): counts.append(d)
        n=len(counts)
        total=np.sum(counts,axis=0)
        for y,stage in enumerate(['wake','N2']):
            details.append([k,n,stage,*total[y],*(['excluded'] if k==3 else []),total[y].sum()])
        acc=[]
        for d in counts:
            train=total-d+.5
            p=train/train.sum(1,keepdims=True)
            if k==3: p=np.column_stack((p,np.zeros(2)))
            with np.errstate(divide='ignore'):
                z=scores(p)[...,:k]
            diff=np.rint((z[0]-z[1])*1e6)
            correct=.5+.5*np.sign(diff)
            freq=d/d.sum(1,keepdims=True)
            acc.append(.5*(correct@freq[0]+(1-correct)@freq[1]))
        a=np.array(acc)
        extended=np.column_stack((a,a[:,3]-a[:,1],a[:,3]-a[:,0]))
        # Resample fixed test-fold scores, not training fits. Descriptive only.
        draws=np.random.default_rng(905204).integers(0,n,(20000,n))
        boot=extended[draws].mean(axis=1)
        for j,name in enumerate(METHODS+['joint_minus_conditional','joint_minus_ordinary']):
            out.append([k,n,name,extended[:,j].mean()*100,*np.quantile(boot[:,j]*100,[.025,.975])])
    save('human','bins people score mean low high',out)
    save('counts','bins people stage no impression content missing total',details)
if __name__=='__main__': main()

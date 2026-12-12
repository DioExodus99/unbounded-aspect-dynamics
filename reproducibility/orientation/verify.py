"""Third probability construction, independent replay and cross-checks of human contrasts."""
from model import *
from itertools import product
import sys

def direct(index,world):
    f,i=divmod(index,100000)
    a,b=list(combinations(range(5),2))[f//5]
    p=[(34+3*int(x))/64 for x in f'{i:05d}']
    d=(f%5+1)/16
    if world==1:d=0
    if world==2:d+=.125
    if world==3:p[1+int(np.argmax(p[1:4]))]=.5
    # Enumerate the hidden orientation and the two labels explicitly with independent signs.
    by_label=np.zeros((2,16))
    local={5:.25,6:1,7:1,8:1,9:.5}.get(world,0)
    for signs in product([-1,1],repeat=5):
        weight=np.prod([r if s==1 else 1-r for s,r in zip(signs,p)])
        for fired,mass in [(0,1-d),(1,d)]:
            if mass==0: continue
            t=list(signs)
            if world==4:t[2]=t[3]=t[1]
            if fired:t[a]*=-1;t[b]*=-1
            for reversed_local,u in [(0,1-local),(1,local)]:
                if not u:continue
                extra=.375 if world==7 else 1 if world==8 else reversed_local if world==9 else 0
                for change,v in [(0,1-extra),(1,extra)]:
                    if not v:continue
                    for label,true in enumerate([1,-1]):
                        for direction in [-1,1]:
                            x=t[0]*true*direction
                            loc=[z*direction*(-1 if reversed_local else 1) for z in t[1:4]]
                            ref=t[4]*direction*(-1 if change else 1)
                            h=sum((1<<j) for j,z in enumerate(loc+[ref]) if x*z==true)
                            by_label[label,h]+=.5*weight*mass*u*v
    assert np.array_equal(by_label[0],by_label[1])
    return by_label[0]

def human():
    # Recompute primary human scores using pandas group-by operations.
    import pandas as pd
    src=ROOT/'results/eeg_no_report'
    x=pd.read_csv(src/'participant_means.tsv',sep='\t')
    y=pd.read_csv(src/'n2_channels.tsv',sep='\t')
    def contrast(df,cols):
        def avg(ds):return df[df.delay_ms.isin(ds)].groupby(['task','id'])[cols].mean()
        return avg([67,83])-avg([17,33])
    amp=contrast(x.pivot(index=['task','id','delay_ms'],columns='component',values='uV').reset_index(),['P1','N2','P3b'])
    spatial=contrast(y,list(y.columns)[3:])
    spatial=spatial.sub(spatial.mean(1),axis=0)
    pairs=pd.read_csv(OUT/'eeg.tsv',sep='\t')
    for s,t in product(['report','no_report'],repeat=2):
        m=amp.loc[s].iloc[:15].mean().values
        local=amp.loc[t].iloc[15:].values*m
        templ=spatial.loc[s].iloc[:15].mean().values
        vote=spatial.loc[t].iloc[15:].values@templ
        scores=[*(local>0).sum(0),int(sum(vote>0)),int(sum((local>0).sum(1)>=2))]
        assert list(pairs.query('training==@s and test==@t').correct)[:5]==scores

def main(src=None):
    raw=None if src is None else np.memmap(src,mode='r',dtype='<u2',shape=(SIZE,10,16))
    checks=list(csv.DictReader((OUT/'checksums.tsv').open(),delimiter='\t'))
    n=0
    h=hashlib.sha256()
    for f in range(50):
        ids=np.array(sorted({0,34987,99999}|{m*1000000-FIRST-f*100000 for m in range(2,7) if (m*1000000-FIRST)//100000==f}))
        indices=ids+100000*f
        p=profiles(f,ids)
        for row,j in enumerate(indices):
            for w in range(10):
                assert np.array_equal(direct(j,w),p[row,w]),(j,w)
        actual=sample(indices,p)
        data=stored(f)
        actions=decisions(p[:,0])
        got=encode(*decode(actual,actions))
        assert np.array_equal(got,data[ids])
        assert checks[f]['phases']==block(f)
        assert hashlib.sha256(ledger(f).read_bytes()).hexdigest()==checks[f]['gzip_sha256']
        assert hashlib.sha256(data).hexdigest()==checks[f]['primary_sha256']
        if raw is not None:
            assert np.array_equal(raw[indices],actual)
            seg=raw[f*100000:(f+1)*100000]
            assert hashlib.sha256(seg).hexdigest()==checks[f]['hist_sha256']
            h.update(seg)
        n+=len(ids)
    if raw is not None:assert h.hexdigest()==json.loads((OUT/'audit.json').read_text())['full_sha256']
    human()
    print(n,'complete phase checks, both labels, 50 ledgers, 20 EEG counts matched')
if __name__=='__main__':main(*sys.argv[1:])

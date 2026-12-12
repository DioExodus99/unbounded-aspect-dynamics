"""Independent probability construction, deterministic replays and output integrity."""
from model import *
from itertools import product
import sys

def direct(f,i):
    # No XOR reduction: explicitly multiply target and reference readings for each state.
    s,r=[(.5,0),(.75,0),(.9375,0),(.75,.015625),(.75,.0625),(.75,.1875)][i//100000]
    freq=((f%5)+1)/16
    p=[(34+3*int(j))/64 for j in f'{i%100000:05d}']
    probs=np.zeros((2,11,8))
    for signs in product([-1,1],repeat=5):
        w=np.prod([pj if a==1 else 1-pj for pj,a in zip(p,signs)])
        for j,pair in enumerate([()]+list(combinations(range(5),2))):
            v=[-a if k in pair else a for k,a in enumerate(signs)]
            for y,label in enumerate([1,-1]):
                for direction in (-1,1):
                    target=label*direction*v[0]
                    other=direction*v[4]
                    local=[target*direction*h for h in v[1:4]]
                    odd=next((k+1 for k,z in enumerate(local) if local.count(z)==1),0)
                    probs[y,j,odd+4*int(target*other==label)]+=w/2
    assert np.array_equal(probs[0],probs[1])
    index=1+f//5
    base=probs[0,0];normal=probs[0,index]
    mismatch=np.delete(probs[0,1:],index-1,axis=0).mean(0)
    blind=freq*s+(1-freq)*r
    ans=[]
    for d,tp,fp in [(freq,s,r),(0,s,r),(freq/8,s,r),(0,s,r+.0625),(freq,s/2,r),
                    (freq,blind,blind),(freq,s,r),(freq,s,r+.0625)]:
        hit=mismatch if len(ans)==6 else normal
        ans.append(np.concatenate([base*(1-d)*(1-fp)+hit*d*(1-tp),base*(1-d)*fp+hit*d*tp]))
    rev=ans[0].reshape(2,2,4)[:,::-1].flatten()
    return np.stack([*ans,rev,.5*(ans[0]+rev)])

def main(path=None):
    checks=list(csv.DictReader((OUT/'checksums.tsv').open(),delimiter='\t'))
    h=hashlib.sha256()
    if path is not None:
        path=Path(path)
        runs=[json.loads((path/(k+'.json')).read_text()) for k in ('first','repeat')]
        assert runs[0]['sha256']==runs[1]['sha256']
    count=0
    for f in range(50):
        if path is not None:
            data=np.memmap(path/f'{f:02}.bin',mode='r',dtype='<u2',shape=(600000,10,16))
            sha=hashlib.sha256(data).hexdigest()
            h.update(data)
            assert all(x['blocks'][f]['sha256']==sha for x in runs)
        for b in range(2*f,2*f+2):
            raw=read(b)
            r=checks[b]
            assert r['block']==block(f) and r['ledger']==sub(b)
            assert r['gzip_sha256']==hashlib.sha256(ledger(b).read_bytes()).hexdigest()
            assert r['raw_ledger_sha256']==hashlib.sha256(raw).hexdigest()
            if path is not None:assert r['block_sha256']==sha
            ids=sorted({100000*a+j for a in range(3) for j in (0,99999)}
                   |{m-FIRST-b*300000 for m in (6614695,10000000,20000000,30000000,LAST) if (m-FIRST)//300000==b})
            loc=np.array(ids)+(b%2)*300000
            q,v,e,c=solve(f,loc)
            for j,i in enumerate(loc):
                assert np.max(abs(direct(f,i)-q[j]))<1e-13
            observed=replay(600000*f+loc,q)
            assert np.array_equal(pack(sampled(observed,v)[0]),raw[ids])
            if path is not None:assert np.array_equal(observed,data[loc])
            count+=len(ids)
    if path is not None:
        assert h.hexdigest()==json.loads((OUT/'audit.json').read_text())['sha256']==runs[0]['sha256']
        (OUT/'runtime.json').write_text(json.dumps(runs,indent=2)+'\n')
    print(count,'full phase replays and 100 compact ledgers checked')
if __name__=='__main__':main(*sys.argv[1:])

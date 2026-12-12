"""Independent samples and finite-support expectations. Never fit to test scores."""
from analysis import *

def replay(n):
    # Independent NumPy random indexing and decoder, shared experiment specification.
    f,i=divmod(n,10000)
    a,b,m=family(f)
    ids=arms(i)
    code=CODES[m]
    z=np.arange(n*500000+1,(n+1)*500000+1,dtype=np.uint64)
    z=z*0x9e3779b97f4a7c15+0x390be290450a657d
    z=(z^(z>>30))*0xbf58476d1ce4e5b9
    z=(z^(z>>27))*0x94d049bb133111eb
    uniform=((z^(z>>31))>>32).astype(np.uint32).reshape(10,2,5,5000)
    full=list(worlds(a,b))
    nom=full[0][:,ids]@np.eye(code.max()+1)[code]
    sc=scores(nom)
    weight=np.rint(1e6*(sc[0]-sc[1])).astype(np.int64)
    out=np.zeros((10,2,6),int)
    for w,dist in enumerate(full):
        for y in range(2):
            acc=np.zeros((6,5000),np.int64)
            for h,j in enumerate(ids):
                edge=np.floor(np.cumsum(dist[y,j])*4294967296)[:-1]
                obs=code[np.searchsorted(edge,uniform[w,y,h],side='right')]
                acc+=weight[h][:,obs]
            out[w,y]=5000+(1-2*y)*np.sign(acc).sum(1)
    return out

def enumerate_cases(f,sim,i=0):
    a,b,m=family(f)
    ids=arms(i)
    code=CODES[m]
    k=code.max()+1
    seq=np.indices([k]*5).reshape(5,-1)
    g=[p[:,ids]@np.eye(k)[code] for p in worlds(a,b)]
    q=g[0]
    sc=scores(q)
    delta=np.rint((sc[0]-sc[1])*1e6).astype(np.int64)
    votes=sum(delta[j][:,seq[j]] for j in range(5))
    predict=.5+.5*np.sign(votes)
    answers=[]; pairs=[]
    lo,hi=geometry(q,np.arange(5))[3:5]
    for w,pr in enumerate(g):
        mass=np.prod([pr[:,h][:,seq[h]] for h in range(5)],axis=0)
        assert np.max(abs(mass.sum(1)-1))<1e-12
        expected=.5*(mass[0]*predict+mass[1]*(1-predict)).sum(1)
        best=.5*np.max(mass,axis=0).sum()
        assert expected.max()<=best+1e-12
        if w==0: assert lo-1e-12<=best<=hi+1e-12
        if w==9: assert np.max(abs(expected-.5))<1.e-12
        if w in (0,6): pairs.append(mass)
        answers.append([START+10000*f+i,WORLDS[w],seq.shape[1],best*100,*(expected*100),np.max(abs(expected*100-sim[w]/200))])
    avg=np.mean(pairs,axis=0)
    # Exploratory unknown direction, equally likely stable or reversed per case.
    opt=.5*np.max(avg,axis=0).sum()
    conditional=.5*(avg[0]*predict[5]+avg[1]*(1-predict[5])).sum()
    assert -1e-12<=opt-conditional<1e-6
    return answers,[START+10000*f+i,opt*100,conditional*100,(opt-conditional)*100]

def main():
    exp=[]; mixed=[]; h=hashlib.sha256()
    with (OUT/'checksums.tsv').open() as f:
        checks=list(csv.DictReader(f,delimiter='\t'))
    for f in range(50):
        assert checks[f]['IDs']==block(f)
        assert hashlib.sha256(ledger(f).read_bytes()).hexdigest()==checks[f]['gzip_sha256']
        d=read(f)
        assert hashlib.sha256(d.tobytes()).hexdigest()==checks[f]['raw_sha256']
        h.update(d.tobytes())
        for i in [0,9999]:
            assert np.array_equal(d[i],replay(f*10000+i)),(f,i)
        e,m=enumerate_cases(f,d[0].sum(1,dtype=np.int32))
        exp.extend(e); mixed.append(m)
    assert h.hexdigest()==json.loads((OUT/'audit.json').read_text())['raw_sha256']
    save('exact','phase world sequences best_for_world '+' '.join(METHODS)+' max_abs_MC_error_pp',exp)
    save('unknown_direction','phase mixture_optimum conditional_log regret_pp',mixed)
    print('100 / 100 endpoint phases reproduced, 50 first designs enumerated over 10 conditions.')
    print('largest anchor discrepancy (pp)',max(r[-1] for r in exp))
    print('max conditional likelihood gap from mixture optimum (pp)',max(r[-1] for r in mixed))
if __name__=='__main__': main()

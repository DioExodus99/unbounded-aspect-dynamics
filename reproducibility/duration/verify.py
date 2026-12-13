"""Check every decision byte and all available block aggregates. Cross-check representative full traces."""
from read import *
import os,subprocess,tempfile,hashlib,random,collections,time
src=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def compare(run,pid):
    n,k,i,j=locate(pid)
    group,_,_,N=max(row for row in groups() if row[0]<=pid)
    x=compute(pid)
    r=subprocess.run([str(run),str(n),str(k),str(pid-group),'1',os.devnull,'verbose'],env={**os.environ,'OMP_NUM_THREADS':'1'},check=True,capture_output=True,text=True)
    z=[l.split() for l in r.stdout.splitlines()]
    for p in z:
        if p[0]=='score':
            t=int(p[1])
            assert list(map(int,p[2:]))==x['exact_int'][t]+x['sample_int'][t],(pid,t,p,x)
        if p[0]=='draw':
            e,o,h=map(int,p[1:4])
            vals=x['thresholds'][e][o][h][:]
            for a,b,c,d in x['raw_counts'][e][o][h]:
                vals+=[c+d,b+d,d]
            assert list(map(int,p[4:]))==vals,(pid,p,vals)
        if p[0]=='result':
            assert list(map(int,p[1:5]))==[pid,x['flags'],i,j]
            assert list(map(int,p[10:]))==sum(x['rounded_evidence'],[])
    assert len(z)==49,(pid,len(z))
    assert x['flags']==stored(pid)
def verify(partial=False):
    records=[]; expected=FIRST
    code=sha((src/'grid.cpp').read_bytes()+(src/'PLAN.md').read_bytes())
    assert sha((src/'PLAN.md').read_bytes())==(src/'PLAN.sha256').read_text().split()[0]
    for path in blocks():
        h=json.loads(path.read_text())
        v=unpack(path.with_suffix('.bin.gz'))
        assert h['first']==expected and len(v)==h['size']==h['last']-expected+1 and h['code']==code
        assert sha(v)==h['sha256'] and h['freq']==np.bincount(np.frombuffer(v,dtype='u1'),minlength=256).tolist()
        n,k,i,j=locate(expected)
        assert n==h['n'] and k==h['k'] and i<j
        assert h['sphere_error']<1e-12
        x=np.array(h['exact'],dtype='int64').reshape(8,5)
        assert x[7,0]*2==1048576*len(v) and x[6,0]+x[0,0]==1048576*len(v)
        assert (x[5]==x[0]).all() and (x[:,3]>=0).all() and x[0,0]>=x[0,2]
        assert not sum(h['freq'][u] for u in range(256) if (u&2 and not u&1) or (u&1 and u&32))
        records.append(h); expected+=len(v)
    assert partial or expected==STOP
    test_ids=set(); rng=random.Random(452019)
    for h in records:
        a,b=h['first'],h['last']
        test_ids.update([a,b,(a+b)//2,rng.randint(a,b)])
        test_ids.update(v[-1] for v in h['best'] if v[-1])
    test_ids.update(v for v in range(1160000000,expected,10000000))
    if expected>1500000000:test_ids.add(1500000000)
    if partial: test_ids=set(sorted(test_ids)[:22]+sorted(test_ids)[-9:])
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'grid'
        subprocess.run(['g++','-O3','-march=native','-fopenmp','-std=c++17',str(src/'grid.cpp'),'-o',str(exe)],check=True)
        for j,pid in enumerate(sorted(test_ids)):
            compare(exe,pid)
    exact=np.array([r['exact'] for r in records],dtype=np.int64).sum(axis=0).reshape(8,5)
    sampled=np.array([r['sampled'] for r in records],dtype=np.int64).sum(axis=0).reshape(8,5)
    total=expected-FIRST
    null=abs(sampled[7,0]/(25600*total)-.5)
    assert null<.001
    res=dict(first=FIRST,last=expected-1,settings=total,cases=total*102400,blocks=len(records),
        all_decision_bytes_checked=True,explicit_cpp_vs_numpy=len(test_ids),IDs_checked=sorted(test_ids),
        sample_prefixes_repeated=sum(min(4096,h['size']) for h in records),
        max_sphere_error=max(h['sphere_error'] for h in records),max_abs_joint_error=max(h['max_err_scaled'] for h in records)/(1048576*25),
        pooled_abs_null_error=float(null),sample_vs_exact_flags_over_3pp=np.array([h['flags'] for h in records]).sum(axis=0).tolist())
    print({k:v for k,v in res.items() if k!='IDs_checked'})
    if not partial:(out/'verification.json').write_text(json.dumps(res,indent=2)+'\n')
if __name__=='__main__':verify('--partial' in sys.argv)

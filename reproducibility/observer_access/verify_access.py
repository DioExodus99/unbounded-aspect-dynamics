from read_access import *
import subprocess,tempfile,random,os,hashlib
sha=lambda s:hashlib.sha256(s).hexdigest()
def verify(partial):
    stats=[];ids=set()
    fingerprint=sha((src/'observer.cpp').read_bytes()+(src.parent/'recovery/grid.cpp').read_bytes()+(src/'PLAN.md').read_bytes())
    assert sha((src/'PLAN.md').read_bytes())==(src/'PLAN.sha256').read_text().split()[0]
    rng=random.Random(95105)
    for path in sorted((out/'ledger').glob('*.json')):
        h=json.loads(path.read_text())
        assert h['first']==FIRST+len(stats)*4000000 and h['last']==h['first']+3999999 and h['code']==fingerprint
        z=cached(h['first'])
        assert len(z)==4000000 and sha(z)==h['sha256'] and np.bincount(np.frombuffer(z,dtype='u1'),minlength=256).tolist()==h['freq']
        assert h['sphere_error']<1e-12
        v=np.array(h['exact'],dtype=np.int64).reshape(8,4)
        assert 2*v[4,0]==2*v[5,0]==2*v[7,0]==v[0,0]+v[6,0]==2097152*4000000
        assert v[0,0]>=max(v[0,1],v[0,2])
        assert not sum(h['freq'][j] for j in range(256) if j&2 and not j&1)
        ids.update([h['first'],h['last']]);ids.update(rng.randint(h['first'],h['last']) for _ in range(10))
        stats.append(h)
    assert len(stats)==64 or partial
    if not partial:ids.add(2000000000)
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'solver'
        subprocess.run(['g++','-O3','-std=c++17','-march=native','-fopenmp',str(src/'observer.cpp'),'-o',str(exe)],check=True)
        for pid in sorted(ids):
            a=solve(pid)
            assert stored(pid)==a['flags']
            vals=subprocess.check_output([str(exe),str(pid-FIRST),'1',os.devnull,'verbose'],text=True,env={**os.environ,'OMP_NUM_THREADS':'1'}).splitlines()
            assert len(vals)==79
            for line in vals:
                v=line.split()
                if v[0]=='result':assert list(map(int,v[1:]))==[pid,a['flags']]
                if v[0]=='score':
                    e=int(v[1]);assert list(map(int,v[2:]))==a['exact_int'][e]+a['sample_int'][e]
                if v[0]=='draw':
                    e,c,l=map(int,v[1:4]);t=a['thresholds'][e][c][l][:]
                    for _,b,f,g in a['pattern_counts'][e][c][l]:t+=[f+g,b+g,g]
                    assert list(map(int,v[4:]))==t
    count=sum(h['size'] for h in stats)
    avg=np.array([h['sampled'] for h in stats],dtype='int64').sum(0).reshape(8,4)/(26624*count)
    e=max(abs(avg[j,0]-.5) for j in [4,5,7]);assert e<.001
    res=dict(first=FIRST,last=FIRST+count-1,settings=count,cases=count*106496,blocks=len(stats),
        all_decision_bytes_checked=True,explicit_cpp_vs_numpy=len(ids),IDs_checked=sorted(ids),
        sample_prefixes_repeated=len(stats)*4096,max_sphere_error=max(v['sphere_error'] for v in stats),
        max_abs_joint_error=max(v['max_err_scaled'] for v in stats)/(2097152*13),largest_pooled_abs_control_error=e,
        sample_vs_exact_flags_over_3pp=np.array([v['extreme'] for v in stats]).sum(0).tolist())
    print({k:v for k,v in res.items() if k!='IDs_checked'})
    if not partial:(out/'verification.json').write_text(json.dumps(res,indent=2)+'\n')
if __name__=='__main__':verify('--partial' in sys.argv)

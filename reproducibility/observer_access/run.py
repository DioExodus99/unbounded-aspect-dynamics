import time,subprocess,os,sys,gzip,hashlib,json,tempfile,collections
from pathlib import Path
src=Path(__file__).resolve().parent
base=src.parents[1];out=base/'results/observer_access/ledger';out.mkdir(parents=True,exist_ok=True)
sha=lambda v:hashlib.sha256(v).hexdigest()
code=sha((src/'observer.cpp').read_bytes()+(src.parent/'recovery/grid.cpp').read_bytes()+(src/'PLAN.md').read_bytes())
assert sha((src/'PLAN.md').read_bytes())==(src/'PLAN.sha256').read_text().split()[0]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'visual';raw=Path(d)/'raw'
    subprocess.run(['g++','-std=c++17','-march=native','-fopenmp','-O3',str(src/'observer.cpp'),'-o',str(exe)],check=True)
    for start in range(0,256000000,4000000):
        first=1785194879+start;stem=f'{first:010d}-{first+3999999:010d}'
        path=out/(stem+'.json');data=out/(stem+'.bin.gz')
        if path.exists() and data.exists():
            h=json.loads(path.read_text())
            assert h['code']==code and sha(gzip.decompress(data.read_bytes()))==h['sha256']
            continue
        def run(cnt,nt):
            p=subprocess.check_output([str(exe),str(start),str(cnt),str(raw)],text=True,env={**os.environ,'OMP_NUM_THREADS':str(nt)})
            return raw.read_bytes(),[s.split() for s in p.splitlines()]
        z,lines=run(4000000,os.environ.get('ACCESS_THREADS','6'))
        assert run(4096,1)[0]==z[:4096]
        a=lines[0]
        h=dict(first=first,last=first+3999999,size=4000000,offset=start,sha256=sha(z),sample_hash=a[3],max_err_scaled=int(a[4]),sphere_error=float(a[5]),code=code)
        h.update({r[0]:list(map(int,r[1:])) for r in lines[1:]})
        freq=collections.Counter(z)
        assert len(z)==4000000 and h['freq']==[freq[i] for i in range(256)]
        data.write_bytes(gzip.compress(z,4,mtime=0));path.write_text(json.dumps(h,sort_keys=True)+'\n')
        print(stem,flush=True)

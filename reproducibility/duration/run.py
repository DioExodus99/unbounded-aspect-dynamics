"""Rebuild only in a fresh directory. Retains blocks and resumes after an interruption."""
from pathlib import Path
import hashlib,gzip,json,subprocess,os,time,math,sys
from collections import Counter
here=Path(__file__).resolve().parent
base=here.parents[1]; out=base/'results/duration'
ledger=out/'ledger'
ledger.mkdir(exist_ok=True,parents=True)
work=Path(os.environ.get('DURATION_TEMP_DIR',base/'duration_build')).resolve()
work.mkdir(exist_ok=True,parents=True)
exe=work/'run_grid'
subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-march=native',str(here/'grid.cpp'),'-o',str(exe)],check=True)
digest=lambda x:hashlib.sha256(x).hexdigest()
code=digest((here/'grid.cpp').read_bytes()+(here/'PLAN.md').read_bytes())
assert digest((here/'PLAN.md').read_bytes())==(here/'PLAN.sha256').read_text().split()[0]
t=time.monotonic()
first=1152093594
def execute(n,k,a,count,first,threads):
    raw=work/f'raw{threads}'
    args=[str(exe),str(n),str(k),str(a),str(count),str(raw)]
    r=subprocess.run(args,check=True,env={**os.environ,'OMP_NUM_THREADS':threads},text=True,capture_output=True)
    parts=[v.split() for v in r.stdout.splitlines()]
    head=parts[0]
    assert len(parts)==8 and head[0]=='block' and int(head[5])==first
    z=raw.read_bytes();raw.unlink();assert len(z)==count
    stats={p[0]:list(map(int,p[1:])) for p in parts[1:5]}
    hist=Counter(z);assert [hist[j] for j in range(256)]==stats['freq']
    stats.update(n=n,k=k,offset=a,first=first,last=first+count-1,size=count,programs=int(head[6]),sample_hash=head[7],laws_hash=head[8],max_err_scaled=int(head[9]),sphere_error=float(head[10]),best=[list(map(int,p[2:])) for p in parts[5:]],sha256=digest(z),code=code)
    return z,stats
blockid=0
for n,sizes in {15: [1660, 54738, 159560, 29135], 18: [4195, 421578, 4685752, 6109379, 530490], 21: [8922, 2221905, 67143608, 334429641, 207879948, 9420774]}.items():
    for k,total in enumerate(sizes,1):
        for a in range(0,total,4000000):
            count=min(4000000,total-a)
            stem=f'{first:010d}-{first+count-1:010d}'
            data=ledger/(stem+'.bin.gz')
            res=ledger/(stem+'.json')
            if res.exists() and data.exists():
                prev=json.loads(res.read_text())
                assert prev['code']==code and prev['sha256']==digest(gzip.decompress(data.read_bytes()))
            else:
                z,d=execute(n,k,a,count,first,os.environ.get('DURATION_THREADS','7'))
                # Repeat the first few thousand of every block with different parallelism.
                small=min(4096,count)
                zz,dd=execute(n,k,a,small,first,'2')
                assert zz==z[:small]
                if small==count:assert d==dd
                data.write_bytes(gzip.compress(z,compresslevel=4,mtime=0))
                res.write_text(json.dumps(d,sort_keys=True)+'\n')
                print(stem,'(n,k)',(n,k),'elapsed',round(time.monotonic()-t,2),'s',flush=True)
            blockid+=1
            first+=count
assert first==1152093594+633101285
print('ALL',first-1152093594,'settings in',blockid,'blocks',flush=True)

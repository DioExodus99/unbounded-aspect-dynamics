"""Repeat sampling and scoring without replacing the archived results."""
from model import *
from pathlib import Path
import os, subprocess, time
from tempfile import TemporaryDirectory

def confirm(src,work):
    def fold(path,keys):
        rows=np.loadtxt(path,dtype='int64',ndmin=2)
        out={}
        for x in rows:
            k=tuple(x[:keys])
            out[k]=out.get(k,0)+x[keys:]
        return {k:tuple(v) for k,v in out.items()}
    tables=[json.loads((src/(mode+'.json')).read_text()) for mode in ('first','repeat')]
    assert all(len(t)==100 for t in tables)
    times=[]
    start=time.perf_counter()
    for i,(a,b) in enumerate(zip(*tables)):
        assert a['start']==b['start']==FIRST+1000000*i and a['threads']!=b['threads']
        with TemporaryDirectory(dir=work) as td:
            directory=Path(td); temp=directory/'data.bin'
            t=time.perf_counter()
            subprocess.run([work/'draw',str(1000000*i),'1000000',temp],check=True,stdout=subprocess.PIPE)
            u=time.perf_counter()
            assert temp.stat().st_size==224000000
            with temp.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
            assert sha==a['sha256']==b['sha256']
            v=time.perf_counter()
            subprocess.run([work/'score',str(i),temp,directory],check=True)
            w=time.perf_counter()
            for j in range(2):
                fn,raw,packed=b['ledger'+str(j)]
                file=ledger(a['start']+500000*j)
                assert file.name==fn
                d=file.read_bytes()
                x=(directory/f'{2*i+j:03}.dat').read_bytes()
                assert len(x)==3000000 and x==gzip.decompress(d)
                assert hashlib.sha256(x).hexdigest()==raw and hashlib.sha256(d).hexdigest()==packed
            for name,keys in [('stats',1),('cells',2),('freq',2)]:
                f=f'{i:02}.'+name
                assert fold(directory/f,keys)==fold(src/f,keys)
            for name in ('flags','audit'):
                f=f'{i:02}.'+name
                assert sorted((directory/f).read_text().splitlines())==sorted((src/f).read_text().splitlines())
            times.append(dict(start=a['start'],threads=int(os.environ['OMP_NUM_THREADS']),sha256=sha,
                seconds=round(u-t,5),hash_seconds=round(v-u,5),scoring_seconds=round(w-v,5),
                check_seconds=round(time.perf_counter()-w,5)))
            (work/'confirm.json').write_text(json.dumps(times,indent=1)+'\n')
            print(i+1,'million verified',round(time.perf_counter()-start,2),flush=True)
if __name__=='__main__':
    confirm(*(Path(x).resolve() for x in sys.argv[1:]))

"""Run in 600,000-protocol blocks. A second pass compares bytes by SHA-256."""
import sys,time,subprocess,os,hashlib,json,shutil
from pathlib import Path
def main(exe,path,repeat):
    exe=Path(exe).resolve()
    directory=Path(path).resolve()
    directory.mkdir(parents=True,exist_ok=True)
    run='repeat' if repeat else 'first'
    if repeat:prior=json.loads((directory/'first.json').read_text())
    whole=hashlib.sha256()
    details=[]
    elapsed=0.
    begin=time.monotonic()
    for f in range(50):
        tmp=directory/(run+str(f)+'.tmp')
        if tmp.exists():raise FileExistsError(tmp)
        if shutil.disk_usage(directory).free<350000000:raise RuntimeError('not enough working space')
        t=time.monotonic()
        res=subprocess.check_output([str(exe),str(f*600000),'600000',str(tmp)],text=True)
        elapsed+=time.monotonic()-t
        assert tmp.stat().st_size==192000000
        sha=hashlib.sha256()
        with tmp.open('rb') as fp:
            while True:
                b=fp.read(4194304)
                if not b:break
                whole.update(b);sha.update(b)
        row=dict(block=f,sha256=sha.hexdigest(),seconds=float(res.strip().splitlines()[-1].split()[2]))
        details.append(row)
        if repeat:
            assert prior['blocks'][f]['sha256']==sha.hexdigest()
            tmp.unlink()
        else:
            dst=directory/f'{f:02}.bin'
            if dst.exists():raise FileExistsError(dst)
            tmp.rename(dst)
        print(run,(f+1)*600000,'designs',round(elapsed,3),'s sampling',round(time.monotonic()-begin,3),'s incl hash',flush=True)
    report=dict(run=run,threads=int(os.environ['OMP_NUM_THREADS']),sha256=whole.hexdigest(),blocks=details,
                sampler_wall_seconds=round(elapsed,3),including_hash_seconds=round(time.monotonic()-begin,3))
    if repeat:assert report['sha256']==prior['sha256']
    (directory/(run+'.json')).write_text(json.dumps(report,indent=2)+'\n')
    print(report['sha256'],flush=True)
if __name__=='__main__':main(sys.argv[1],sys.argv[2],len(sys.argv)>3)

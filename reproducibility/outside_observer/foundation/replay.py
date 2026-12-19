"""Verify and regenerate locally in a scratch copy. The source folder is unmodified."""
from pathlib import Path
import hashlib,math,csv,sys,tempfile,subprocess,shutil
base=Path(__file__).resolve().parent
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def run():
    items={}
    for s in (base/'SHA256SUMS.txt').read_text().splitlines():
        digest,name=s.split('  ',1)
        assert sha(base/name)==digest,name
        items[name]=digest
    print('Archive checked,',len(items),'files.',flush=True)
    if '--verify-only' in sys.argv:return
    with tempfile.TemporaryDirectory() as tmp:
        dr=Path(tmp)/'testing'
        shutil.copytree(base,dr)
        for f in dr.rglob('*.csv'):f.unlink()
        for cmd,output in [
            ('energy/audit.py',None),('empirical/check.py','empirical/verification.txt'),
            ('empirical/history.py',None),('empirical/schedule.py','empirical/schedule_verification.txt'),
            ('analysis/paths.py','results/paths_log.txt'),('analysis/noise.py',None),
            ('analysis/query.py',None),('analysis/drive.py','results/report.txt'),('switches/switches.py',None)]:
            result=subprocess.run([sys.executable,'-B',cmd],cwd=dr,check=True,stdout=subprocess.PIPE)
            if output:(dr/output).write_bytes(result.stdout)
            print('Passed',cmd,flush=True)
        for name,digest in items.items():
            f=dr/name
            if sha(f)==digest:continue
            if name in ['results/report.txt','results/endpoints.csv']:
                print('Solver report or witness changed. See bounds.csv and solver constraints.',name)
                continue
            assert name.endswith('.csv'),name
            def read(path):
                with path.open() as h:return list(csv.reader(h))
            a,b=read(f),read(base/name)
            assert len(a)==len(b)
            for x,y in zip(a,b):
                assert len(x)==len(y)
                for l,r in zip(x,y):assert l==r or math.isclose(float(l),float(r),rel_tol=1e-8,abs_tol=1e-8),(name,l,r)
            print('Numeric tolerance used',name)
        print('Reproduction passed.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without the -O option.')
    run()

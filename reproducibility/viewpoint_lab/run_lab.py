"""Replay into a temporary directory and compare every recorded output. No network access required with the pinned Git objects present."""
from pathlib import Path
import tempfile,sys,os,subprocess,hashlib,shutil
root=Path(__file__).resolve().parent
for p in (root/'plan').glob('*.sha256'):
    for line in p.read_text().splitlines():
        h,name=line.split()
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h
with tempfile.TemporaryDirectory() as tmp:
    base=Path(tmp)/'work'
    shutil.copytree(root,base)
    for name in ['results','templates']:
        shutil.rmtree(base/name);(base/name).mkdir()
    def run(file,*args):
        subprocess.run([sys.executable,'-B',str(base/'code'/file),*args],check=True,cwd=base,env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1'),stdout=subprocess.DEVNULL)
    run('scenes.py');run('observer.py');run('rest.py');run('water.py')
    if len(sys.argv)>1:
        run('prepare.py',str(Path(sys.argv[1]).resolve()),tmp)
        run('recall.py',str(Path(tmp)/'features.csv'))
    else:print('Skipping raw-source rebuild and EEG replay. Pass a Git checkout containing b5341445 as the argument for both.')
    for p in sorted([*root.glob('results/*'),*root.glob('templates/*'),root/'inputs/observer_items.csv']):
        if len(sys.argv)==1 and p.name=='recall_comparison.csv':continue
        new=base/p.relative_to(root)
        if p.read_bytes()!=new.read_bytes():
            import pandas as pd
            if p.suffix!='.csv':raise ValueError(p.name)
            pd.testing.assert_frame_equal(pd.read_csv(p),pd.read_csv(new),atol=1e-10,rtol=1e-10)
        print('replayed',p.name)

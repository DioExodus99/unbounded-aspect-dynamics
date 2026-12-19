"""Verify and regenerate in a scratch directory using Python 3.10+."""
import os,sys,hashlib,subprocess,shutil,tempfile,csv,zlib,base64
from pathlib import Path
from render import assemble,CHAPTERS
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def check():
    if not __debug__:raise RuntimeError('The checks require ordinary Python assertions')
    manifest=(HERE/'SHA256SUMS.txt').read_text().splitlines()
    for item in manifest:
        hexsum,path=item.split('  ',1)
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==hexsum,path
    assert (HERE/'inputs/energy.tsv').read_bytes()==(ROOT/'results/ion_routes/energy.tsv').read_bytes()
    for name in ['phases.tsv','interruptions.tsv']:
        assert (HERE/'inputs'/name).read_bytes()==(ROOT/'results/pump_state'/name).read_bytes()
    assert (HERE/'inputs/schedule.csv').read_bytes()==(HERE/'foundation/empirical/schedule.csv').read_bytes()
    print('Verified',len(manifest),'files and the four input copies.')
    with tempfile.TemporaryDirectory() as tmp:
        top=Path(tmp)/'outside_observer'
        shutil.copytree(HERE,top,ignore=shutil.ignore_patterns('__pycache__','foundation'))
        for key,lo,hi,title,_,_ in CHAPTERS:
            section=top/key
            outputs=['questions.json']+[p.name for p in section.glob('*.csv')]
            for name in outputs:(section/name).unlink()
            env=dict(os.environ,UAD_ROOT=str(ROOT),PYTHONUTF8='1',PYTHONHASHSEED='0')
            subprocess.run([sys.executable,'-B',str(section/'run.py')],cwd=section,env=env,check=True)
            for name in outputs:
                data=(section/name).read_bytes()
                assert data==(HERE/key/name).read_bytes(),(key,name)
            print('Verified',title,'with',hi-lo+1,'questions.')
        independent=subprocess.check_output([sys.executable,'-B',str(top/'paths/check_schedule.py')],cwd=top)
        assert independent.decode('utf-8').splitlines()==(HERE/'paths/independent.txt').read_text().splitlines()
        print('Independent minimum-schedule calculation passed.')
        folder=ROOT/'results'/'outside_observer'
        if '--grid' in sys.argv:
            rerun=Path(tmp)/'grid'
            rerun.mkdir()
            subprocess.run([sys.executable,'-B',str(top/'grid.py'),str(rerun)],check=True)
            for filename in ['summary.json','scores.csv','paired.csv','severity.csv','examples.csv']:
                assert (rerun/filename).read_bytes()==(folder/filename).read_bytes(),filename
            def ledger(path):
                with path.open(encoding='utf8') as f:
                    for row in csv.DictReader(f):
                        raw=zlib.decompress(base64.b64decode(row.pop('decisions')))
                        assert len(raw)==200000 and hashlib.sha256(raw).hexdigest()==row['sha256']
                        yield row
            expected=list(ledger(folder/'cases.csv'))
            assert len(expected)==101 and expected==list(ledger(rerun/'cases.csv'))
            print('Reproduced 10.1 million case records and checked the six conditions independently.')
        for name,body in assemble(top,folder).items():
            assert (ROOT/name).read_text(encoding='utf-8')==body,name
    print('All 101 answers, 404 checks, 7 Markdown pages, combined records and HTML reader reproduced.')
    if '--foundation' in sys.argv:subprocess.run([sys.executable,'-B',str(HERE/'foundation/replay.py')],check=True)
if __name__=='__main__':check()

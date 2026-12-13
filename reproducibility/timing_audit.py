"""Run after the individual audits. Checks all seven non-sampling bits in every timing row."""
import subprocess,sys,tempfile,hashlib,json,gzip
from pathlib import Path
src=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    binary=Path(tmp)/'check'
    subprocess.run(['g++','-O3','-std=c++17',str(src/'timing_audit.cpp'),'-o',binary],check=True)
    for name in sys.argv[1:] or ['recovery','duration']:
        assert name in ('recovery','duration')
        output=src.parent/'results'/name
        p=subprocess.Popen([str(binary),name],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
        hashes=hashlib.sha256();amount=0
        for f in sorted((output/'ledger').glob('*.bin.gz')):
            data=gzip.decompress(f.read_bytes())
            p.stdin.write(data);hashes.update(data);amount+=len(data)
        p.stdin.close();v=p.stdout.read();assert p.wait()==0
        assert amount==int(v)=={'recovery':916088389,'duration':633101285}[name]
        stats=dict(independently_checked_rows=amount,exact_flag_mask=251,disagreements=0,concatenated_byte_sha256=hashes.hexdigest())
        print(stats)
        (output/'exact_audit.json').write_text(json.dumps(stats,indent=2)+'\n')

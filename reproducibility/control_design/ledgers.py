"""Transcode each 10,000-row engine block losslessly. No selection."""
from model import *
import gzip
OUT=ROOT/'results/control_design'
def block(f):
    n=START+10000*f
    return f'{n}-{n+9999}'
def ledger(f): return OUT/'ledgers'/(block(f)+'.u16.gz')
def read(f):
    return np.frombuffer(gzip.decompress(ledger(f).read_bytes()),dtype='<u2').reshape(10000,10,2,6)
def pack(filename):
    assert Path(filename).stat().st_size==120000000
    ledger(0).parent.mkdir(parents=True,exist_ok=True)
    with open(filename,'rb') as r:
        for f in range(50):
            raw=r.read(2400000)
            ledger(f).write_bytes(gzip.compress(raw,compresslevel=5,mtime=0))
            assert read(f).tobytes()==raw
if __name__=='__main__':
    import sys
    pack(sys.argv[1])

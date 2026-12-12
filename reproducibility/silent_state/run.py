"""Create the score ledgers with deterministic case addressing."""
from model import *
import ctypes,sys,gzip,hashlib
def block(b):
    n=FIRST+5000*b
    return f'{n:07d}-{n+4999:07d}'
def ledger(b):
    return OUT/'ledgers'/(block(b)+'.u16.gz')
def read(b):
    return np.frombuffer(gzip.decompress(ledger(b).read_bytes()),'<u2').reshape(5000,10,2,8,2)
def sim(lib,start,n):
    f,i=divmod(start,10000)
    assert 0<=start<100000 and n>0 and i+n<=10000
    probs,act,_,_=experiment(f,np.arange(i,i+n))
    p=np.ascontiguousarray(probs)
    a=np.ascontiguousarray(act)
    data=np.empty((n,10,2,8,2),dtype='<u2')
    fn=lib.simulate
    fn.argtypes=[ctypes.c_int]*2+[ctypes.c_void_p]*3
    fn.restype=None
    fn(start,n,p.ctypes.data,a.ctypes.data,data.ctypes.data)
    return data
def run(path,repeat):
    lib=ctypes.CDLL(str(Path(path).resolve()))
    h=hashlib.sha256()
    for b in range(20):
        data=np.concatenate([sim(lib,5000*b+j,500) for j in range(0,5000,500)])
        raw=data.tobytes()
        h.update(raw)
        if not repeat:
            ledger(b).parent.mkdir(parents=True,exist_ok=True)
            ledger(b).write_bytes(gzip.compress(raw,compresslevel=5,mtime=0))
        assert np.array_equal(read(b),data)
        print((b+1)*5000,'experiments',flush=True)
    print(h.hexdigest())
if __name__=='__main__':run(sys.argv[1],len(sys.argv)>2)

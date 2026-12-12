"""Create an offline browser implementation from the fixed numerical tables."""
from ledgers import *
import json,base64
def build_viewer():
    collection=[]
    for f in range(50):
        cut,coeff,_=tables(f)
        collection.append(cut.tobytes()+coeff.tobytes())
    data=b''.join(collection)
    assert hashlib.sha256(data).hexdigest()=='3eea0066964cef3be2729efb99e1e331818a45c91250da6430251543a4f16b1a'
    text=Path(__file__).with_name('viewer.html').read_text()
    info=[CAUSE,PAIRS,FORMATS,READINGS,[p[0] for p in PROBES],WORLDS]
    text=text.replace('__MODEL__',base64.b64encode(gzip.compress(data,mtime=0)).decode('ascii'))
    (OUT/'Explorer.html').write_text(text.replace('__INFO__',json.dumps(info)))
if __name__=='__main__': build_viewer()

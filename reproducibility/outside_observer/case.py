"""Read a single indexed synthetic case from the release ledger without NumPy."""
from pathlib import Path
import zlib,base64,csv,hashlib,json,sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def read(k):
    if not 0<=k<10100000:raise ValueError('Use a case number from zero to 10,099,999.')
    n,i=divmod(k,100000)
    with (ROOT/'results/outside_observer/cases.csv').open() as f:
        row=next(r for r in csv.DictReader(f) if int(r['n'])==n)
    raw=zlib.decompress(base64.b64decode(row['decisions']))
    assert len(raw)==200000 and hashlib.sha256(raw).hexdigest()==row['sha256']
    mask=int.from_bytes(raw[2*i:2*i+2],'little')
    h,j=divmod(i,25);h,v=divmod(h,20);h,u=divmod(h,20);label,l=divmod(h,5)
    sign=2*label-1;L=(1,2,4,8,16)[l]
    a=int(row['dx_milli']);b=int(row['dy_milli'])
    ex=25*L*(2*u-19)+40*(j-12);ey=25*L*(2*v-19)+40*(j-12)
    x=sign*a;y=sign*b
    reg=json.loads((HERE/'registry.json').read_text(encoding='utf8'))[n]
    ans={}
    for shift,(key,X,Y) in enumerate([('clean',x,y),('ordinary',x+ex,y+ey),('shared',x+ex,y+ex),('first',x+ex,0),('drop',x+ex,0 if v<4 else y+ey),('null',ex,ey)]):
        code=(mask>>(2*shift))&3
        val=X*a+Y*b
        assert code==1+(val>0)-(val<0)
        ans[key]={'normalized_pair':[X/1000,Y/1000],'both_methods':['A','tie','B'][code]}
    return {'case':k,'phase':reg['phase'],'question':reg['question'],'rival':'AB'[label],'L':L,'u':u,'v':v,'j':j,
            'X':reg['x'],'Y':reg['y'],'raw_centers':[reg['a'],reg['b']],'resolution':reg['scale'],'decisions':ans}
if __name__=='__main__':
    print(json.dumps(read(int(sys.argv[1].replace(',','')) if len(sys.argv)>1 else 0),indent=2,ensure_ascii=False))

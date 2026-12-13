"""Check archived counts, independently reconstruct the required phases and null flags."""
from model import *
from time import perf_counter
def tsv(key):
    with (OUT/(key+'.tsv')).open() as stream:return list(csv.DictReader(stream,delimiter='\t'))
def selection():
    return sorted({FIRST+i*1000000+d for i in range(100) for d in (0,1,399979,500000,999999)}|
        set(range(40000000,LAST+1,10000000))|{36005468,100015054,97125512,97152576})
def main():
    t=perf_counter()
    files=tsv('checksums')
    assert len(files)==200 and sorted((OUT/'ledger').glob('*.gz'))==[ledger(FIRST+i*500000) for i in range(200)]
    flags=sorted((int(r['phase']),RULES.index(r['method']),int(r['numerator_20000'])) for r in tsv('null_flags'))
    found=[];replayed=[];counts=np.zeros(8,dtype=np.int64)
    tests=selection()
    for i,r in enumerate(files):
        lo=FIRST+500000*i
        assert lo==int(r['first']) and int(r['last'])==lo+499999
        path=ledger(lo);d=path.read_bytes()
        assert path.name==r['file'] and hashlib.sha256(d).hexdigest()==r['gzip_sha256']
        raw=gzip.decompress(d)
        assert len(raw)==3000000 and hashlib.sha256(raw).hexdigest()==r['raw_sha256']
        rows=np.frombuffer(raw,dtype='<i2').reshape(-1,3)
        counts+=np.bincount(np.flatnonzero(np.unpackbits(rows[:,2].astype('uint8'),bitorder='little'))%8,minlength=8)
        for n in (x for x in tests if lo<=x<lo+500000):
            z=solve(n)
            assert np.array_equal(z['row'],rows[n-lo])
            for j,val in enumerate(z['o'][9]):
                if abs(int(val)-10000)>600:found.append((n,j,int(val)))
            i0,a,ex,passed=alternative(z)
            assert not z['stable'][8] or passed
            g,s,h=boundary(z)
            for k,w in zip((0,.25,.5,1),(1,3,4,5)):
                assert g-s*k==(z['e'][w,5]-z['e'][w,0])/4096
            for mat,den in ((z['e'],4096),(z['o'],20000)):
                x,y=mat[:,3]/den,mat[:,1]/den
                u,v,w=sphere(x,y)
                assert np.array_equal(np.sign(x-y),np.sign(u-v))
                assert np.allclose(u/(1-w),x,rtol=0,atol=1e-14) and np.allclose(v/(1-w),y,rtol=0,atol=1e-14)
            replayed.append([n,*z['row'],int(z['e'][0,5]),int(z['o'][0,5]),i0,int(passed),h])
    assert [r[0] for r in replayed]==tests and found==flags
    m=tsv('methods')
    assert list(counts)==[int(m[j][field]) for j,field in [(5,'primary'),(4,'primary'),(8,'primary'),(5,'all_four'),(8,'all_four'),(5,'cell_loss'),(8,'cell_loss'),(3,'primary')]]
    assert all(abs(float(r['sample'])-.5)<=.001 for r in tsv('worlds') if r['condition']=='Null')
    assert all(abs(float(r['expected'])-.5)==0 for r in tsv('worlds') if r['condition']=='Null')
    assert all(int(r['wins_vs_keep'])+int(r['ties'])+int(r['losses'])==100000000 for r in tsv('worlds'))
    if (OUT/'runtime.json').exists():
        runtime=json.loads((OUT/'runtime.json').read_text())
        for i in range(100):
            rows=[runtime[mode][i] for mode in ('first','repeat','confirm')]
            assert len({z['sha256'] for z in rows})==1 and len({z['threads'] for z in rows})==3
            assert all(z['start']==FIRST+i*1000000 for z in rows)
    write('replay','phase pooled_minus_keep learned_minus_pooled bits expected_pooled4096 sampled_pooled20000 exploratory_mask exploratory_pass swap_limit',replayed)
    print(f'{len(files)} ledgers | {len(tests)} complete replays | {len(found)} null flags | {perf_counter()-t:.3f} s')
if __name__=='__main__':main()

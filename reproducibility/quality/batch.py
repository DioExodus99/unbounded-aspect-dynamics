"""Generate first-pass digests. Then regenerate, check and score the same counts."""
from pathlib import Path
import sys,os,hashlib,subprocess,time,json,gzip
FIRST=36005205
OUT=Path(__file__).resolve().parents[2]/'results/quality'
def block(i):
    a=FIRST+i*1000000
    return f'{a:09d}-{a+999999:09d}'
def main(directory,mode='first',start='0'):
    work=Path(directory).resolve()
    assert mode in ('first','repeat')
    prior=json.loads((work/'first.json').read_text()) if mode=='repeat' else None
    if prior:(OUT/'ledger').mkdir(parents=True,exist_ok=True)
    output=work/(mode+'.json')
    run=json.loads(output.read_text())[:int(start)] if int(start) else []
    assert len(run)==int(start)
    begin=time.monotonic()
    for i in range(int(start),100):
        temp=work/f'{mode}-{i:02}.bin'
        if temp.exists():raise FileExistsError(temp)
        t=time.monotonic()
        msg=subprocess.check_output([work/'draw',str(i*1000000),'1000000',temp],text=True)
        dur=time.monotonic()-t
        assert temp.stat().st_size==224000000 and int(msg.split()[0])==1000000
        t=time.monotonic()
        with temp.open('rb') as stream:
            digest=hashlib.file_digest(stream,'sha256').hexdigest()
        row=dict(start=FIRST+i*1000000,threads=int(os.environ['OMP_NUM_THREADS']),seconds=round(dur,5),sha256=digest,hash_seconds=round(time.monotonic()-t,5))
        if prior:
            assert prior[i]['sha256']==digest
            t=time.monotonic()
            subprocess.run([work/'score',str(i),temp,work],check=True)
            row['scoring_seconds']=round(time.monotonic()-t,5)
            for h in range(2):
                p=work/f'{2*i+h:03}.dat'
                data=p.read_bytes()
                assert len(data)==3000000
                # Two half-million rows per block file pair. Sorting is numerical by phase.
                lo=FIRST+1000000*i+h*500000
                dst=OUT/'ledger'/f'{lo:09d}-{lo+499999:09d}.i16.gz'
                blob=gzip.compress(data,compresslevel=3,mtime=0)
                dst.write_bytes(blob)
                assert gzip.decompress(dst.read_bytes())==data
                row['ledger'+str(h)]=[dst.name,hashlib.sha256(data).hexdigest(),hashlib.sha256(blob).hexdigest()]
                p.unlink()
        temp.unlink()
        run.append(row)
        output.write_text(json.dumps(run,indent=2)+'\n')
        print(mode,i+1,'million',round(time.monotonic()-begin,2),'s elapsed',round(sum(x['seconds'] for x in run),2),'s sampling',flush=True)
if __name__=='__main__':main(*sys.argv[1:])

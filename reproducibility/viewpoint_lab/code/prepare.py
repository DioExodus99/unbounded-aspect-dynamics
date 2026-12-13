"""Regenerate aggregate molecular inputs and temporarily read de-identified EEG features at one pinned revision."""
import hashlib,subprocess,sys,io,json
from pathlib import Path
import pandas as pd
import numpy as np
base=Path(__file__).resolve().parents[1]
rev='b5341445d49a78178bae8b40032cb5bab96557cb'
hashes={}
def table(repo,name):
    b=subprocess.check_output(['git','-C',str(repo),'show',rev+':results/'+name])
    hashes[name]=hashlib.sha256(b).hexdigest()
    return pd.read_csv(io.BytesIO(b),sep='\t',compression='gzip')
def prepare(repo,folder):
    rows=[]
    for s in ['Na','K']:
        items=pd.concat([table(repo,'first_snapshot/inputs/%s_%d.tsv.gz'%(s,i)) for i in range(4)])
        assert sorted(items.anchor.unique())==list(range(64))
        assert not items.duplicated(['anchor','ion','region','water']).any()
        assert (items.groupby(['anchor','ion','region']).water.transform('count')==items['count']).all()
        assert ((items.exit_bits&items.turnover_bits)==items.turnover_bits).all()
        assert items.exit_bits.between(0,7).all()
        for (reg,i),g in items.groupby(['region','anchor']):
            rows.append([s,reg,i,*np.bincount(g.exit_bits,minlength=8)])
    # In the column names, 1 means absent. Print in chronological order 50, 100 and 200 ps.
    dest=base/'inputs'/'water_counts.csv'
    water=pd.DataFrame(rows,columns=['ion','region','anchor']+[format(i,'03b')[::-1] for i in range(8)]).to_csv(index=False,lineterminator='\n')
    if dest.exists():assert dest.read_text()==water
    else:dest.write_text(water)
    d=table(repo,'dream_probe/features.tsv.gz')
    assert set(d.length)=={2,4,8,12,20}
    assert not d.duplicated(['study','episode','length']).any()
    assert (d.groupby(['study','episode']).length.size()==5).all()
    assert np.isfinite(d.iloc[:,6:]).all().all()
    d=d[d.report.notna()].copy()
    assert (d.groupby('length').size()==368).all()
    d=d[((d.study=='turku')&(d.stage==5))|((d.study=='oudiette')&(d.stage==0))]
    assert (d.groupby('length').size()==336).all()
    d.to_csv(folder/'features.csv',index=False)
    f=base/'inputs'/'source_hashes.json'; content={'revision':rev,'sha256':hashes}
    if f.exists():assert json.loads(f.read_text())==content
    else:f.write_text(json.dumps(content,indent=2)+'\n')
if __name__=='__main__':prepare(sys.argv[1],Path(sys.argv[2]))

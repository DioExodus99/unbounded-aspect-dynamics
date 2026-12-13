"""Exploratory count of policy disagreements and duplicate response laws.
Validate each archived bit against an independent table over the raw weights.
"""
from read_access import *
import csv
def matrix():
    # 160,000 weight vectors, four excluded directions, four possible observer headings.
    w=np.stack(np.unravel_index(np.arange(160000),(20,20,20,20)),axis=1)+1
    def policy(x,h):
        v=np.roll(x,-h,axis=1)
        a=v[:,0]+v[:,2]
        b=v[:,0]+v[:,1]
        pairs=np.stack([a,b,v[:,0]],axis=1)
        return abs(2*pairs-v.sum(1)[:,None]).argmin(1),v.argmax(1)
    masks=np.zeros((len(w),4,4),np.uint8)
    for h in range(4):
        a,b=policy(w,h)
        for ex in range(4):
            z=w.copy();z[:,ex]=0
            c,d=policy(z,h)
            masks[:,ex,h]=(a!=c).astype(np.uint8)+2*(b!=d)
    return sum(np.roll(masks,-j,axis=2)*(4**j) for j in range(4)).reshape(-1)
codes=matrix();assert len(codes)==2560000
a=codes%4;b=codes//4%4
joint=((a>0)&(b>0))
stats=dict(scenes=len(codes),probe_changed=int(sum((a&1)>0)),move_changed=int(sum((a&2)>0)),
       neither_changed=int(sum(a==0)),both_changed=int(sum(a==3)),at_least_one_each_heading=int(joint.sum()),
       patterns=len(np.unique(codes)))
stats['max_response_laws']=int(sum((10 if any(i&1 for i in ds) else 1)*(10 if any(i&2 for i in ds) else 1)
    for z in np.unique(codes) for ds in [[int(z)//(4**j)%4 for j in range(4)]]))
print(stats,flush=True)
if '--enumerate' in sys.argv:sys.exit()
complete=np.zeros((256,100),dtype=np.uint8);used=set()
for f in sorted((out/'ledger').glob('*.bin.gz')):
    offset=(int(f.name[:10])-FIRST)//100
    data=np.frombuffer(gzip.decompress(f.read_bytes()),dtype='u1').reshape(-1,100)
    k=codes[offset:offset+len(data)]
    assert (((data&8)>0)==joint[offset:offset+len(k),None]).all()
    for key,ix in zip(*np.unique(k,return_index=True)):
        if key not in used:complete[key]=data[ix]&251;used.add(key)
    # Only the Monte Carlo indicator can differ between equal response laws.
    assert np.array_equal(complete[k],data&251)
    assert offset+len(k)<=len(codes)
assert offset+len(k)==len(codes)
hist=np.bincount(codes,minlength=256)
rows=[]
for i in sorted(used):
    rows.append(dict(code=int(i),headings=''.join(['-','P','M','B'][int(i)//(4**j)%4] for j in range(4)),scenes=int(hist[i]),
        exact_strength_pairs=int((complete[i]&1).sum()),both_beat_singles=int(((complete[i]&2)>0).sum())))
assert sum(r['scenes']*r['exact_strength_pairs'] for r in rows)==json.loads((out/'summary.json').read_text())['exact_pass']
with (out/'policy_patterns.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
(out/'structure.json').write_text(json.dumps(stats,indent=2)+'\n')

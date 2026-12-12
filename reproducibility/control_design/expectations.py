"""Exploratory, exhaustive check of the stable/reversed result. No MC sampling."""
from analysis import *
import sys

def build_cells(path):
    with open(path,'wb') as out:
        for f in range(50):
            a,b,k=family(f)
            code=CODES[k]
            mat=np.eye(code.max()+1)[code]
            p=list(worlds(a,b))
            q=p[0]@mat
            z=scores(q)
            c=np.zeros((41,7),dtype=[('prob','<f8',(4,)),('vote','<i4',(6,))])
            c['prob'][:,:mat.shape[1],:]=np.concatenate((q,p[6]@mat)).transpose(1,2,0)
            c['vote'][:,:mat.shape[1],:]=np.rint(1e6*(z[0]-z[1])).transpose(0,2,1)
            out.write(c.tobytes())

def report(path):
    x=np.fromfile(path,dtype='<f8').reshape(50,10000,16)
    assert abs(x[:,:,15]-1).max()<1e-10
    assert (x[:,:,:6].max(2)<=x[:,:,12]+1e-10).all()
    assert (x[:,:,6:12].max(2)<=x[:,:,13]+1e-10).all()
    gap=x[:,:,14]-.5*(x[:,:,5]+x[:,:,11])
    assert gap.min()>-1e-10 and gap.max()<1e-6
    with (OUT/'exact.tsv').open() as fh:
        for r in csv.DictReader(fh,delimiter='\t'):
            if r['world'] not in ('nominal','response reversed'): continue
            f=(int(r['phase'])-START)//10000
            j=0 if r['world']=='nominal' else 1
            ref=np.array([float(r[m])/100 for m in METHODS+['best_for_world']])
            assert np.max(abs(ref-x[f,0,[*range(j*6,j*6+6),12+j]]))<1e-10
    rows=[]
    for label,v in ([(block(f),x[f]) for f in range(50)]+[('all',x.reshape(-1,16)),
            ('report_pair',x[[family(f)[1]==4 for f in range(50)]].reshape(-1,16)),
            ('other_pairs',x[[family(f)[1]!=4 for f in range(50)]].reshape(-1,16))]):
        for j,name in enumerate(['nominal','reversed','equal_mixture']):
            m=v[:,:6] if j==0 else v[:,6:12] if j==1 else .5*(v[:,:6]+v[:,6:12])
            d=m[:,3]-m[:,1]
            rows.append([label,name,len(m),*(m.mean(0)*100),v[:,12+j].mean()*100,(d>1.e-10).sum(),(abs(d)<=1.e-10).sum(),(d< -1.e-10).sum()])
    save('population','IDs condition n '+' '.join(METHODS)+' optimum wins ties losses',rows)
    print('sequences',100000*sum(k**5 for k in (3,3,6,5,7)),'max mixture regret (pp)',100*gap.max())
if __name__=='__main__':
    (build_cells if sys.argv[1]=='build' else report)(sys.argv[2])

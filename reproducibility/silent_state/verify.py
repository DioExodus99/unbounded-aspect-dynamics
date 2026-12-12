"""Independent enumeration by explicit paths and replay with NumPy."""
from summary import *
from itertools import product
import csv

def independently(f,i,w):
    # A separate implementation of the formulas and event branches.
    a,b,c,d=map(int,f'{i:04d}')
    avail=(10+9*a)/100
    fidelity=(55+4*b)/100
    effect=(c+1)/40
    if w in [1,7]:effect/=4
    if w in [4,8]:effect*=-1
    pair=list(combinations(range(5),2))[f]
    fail=(1+d)/20
    mass=np.zeros((2,72))
    for y in (0,1):
        probs=[]
        for coeff in [1,.8,.6]:
            t=.5+coeff*effect*(1-2*y)
            probs.append([1-t,t])
        for response,v,bias in [(avail,fidelity,.25),(.1+.9*avail,.075+.85*fidelity,.6)]:
            t=v if y==0 else 1-v
            if w==2:t=bias+(1-bias)*t
            if 5<=w<=8:response=0.
            probs.append([1-response,response*(1-t),response*t])
        for path in product(range(2),range(2),range(2),range(3),range(3)):
            prob=1.
            for h,val in enumerate(path):prob*=probs[h][val]
            for drop,weight in [(False,1-fail),(True,fail)]:
                result=list(path)
                if w==6:result[1:3]=[result[0]]*2
                if drop:
                    for j in pair:result[j]=0
                j,k,l,m,n=result
                mass[y,36*j+18*k+9*l+3*m+n]+=weight*prob
    if w==3:
        mass*=.6
        mass[:,0]+=.4
    if w==9: mass[:]=(mass[0]+mass[1])/2
    return mass

def replay(index):
    f,i=divmod(index,10000)
    p,v,expected,coverage=experiment(f,[i])
    dist=p[0]
    z=np.arange(index*100000+1,(index+1)*100000+1,dtype=np.uint64)
    z=z*0x9e3779b97f4a7c15+0x513344ac8052dd2d
    z=(z^(z>>30))*0xbf58476d1ce4e5b9
    z=(z^(z>>27))*0x94d049bb133111eb
    draws=((z^(z>>31))>>32).reshape(10,2,5000)
    out=np.empty((10,2,8,2),int)
    for w in range(10):
        assert abs(independently(f,i,w)-dist[w]).max()<1e-12
        for y in (0,1):
            cuts=np.floor(np.cumsum(dist[w,y])[:-1]*4294967296.)
            seq=np.searchsorted(cuts,draws[w,y],side='right')
            acted=v[0][seq]
            out[w,y,:,0]=5000+(1-2*y)*acted.sum(0)
            out[w,y,:,1]=(acted!=0).sum(0)
    return out

def main():
    checks=list(csv.DictReader((OUT/'checksums.tsv').open(),delimiter='\t'))
    h=hashlib.sha256()
    trials=0
    for b in range(20):
        d=read(b)
        assert checks[b]['ids']==block(b)
        assert hashlib.sha256(ledger(b).read_bytes()).hexdigest()==checks[b]['compressed_sha256']
        assert hashlib.sha256(d.tobytes()).hexdigest()==checks[b]['raw_sha256']
        h.update(d.tobytes())
        for i in sorted(set([0,4999,1789,3297,123]+([1000000-FIRST-b*5000] if FIRST+b*5000<=1000000<FIRST+(b+1)*5000 else []))):
            assert np.array_equal(replay(b*5000+i),d[i]),b*5000+i
            trials+=1
    assert h.hexdigest()==json.loads((OUT/'audit.json').read_text())['raw_sha256']
    print(trials,'complete protocol replays matched. Side-specific counts',trials*320)
if __name__=='__main__':main()

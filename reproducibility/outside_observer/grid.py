"""Run the frozen matched diagnostic suite. Python 3.10+ and NumPy."""
from pathlib import Path
from fractions import Fraction
import sys,json,csv,hashlib,base64,zlib
import numpy as np
from check_grid import verify
from render import START,CHAPTERS

HERE=Path(__file__).resolve().parent
KEYS=['clean','ordinary','shared','first','drop','null']
LEVELS=[1,2,4,8,16]
N=100000
COUNT=101
def model_delta(row):
    return tuple(round(1000*(Fraction(str(b))-Fraction(str(a)))/Fraction(str(s)))
                 for a,b,s in zip(row['a'],row['b'],row['scale']))
def read_plan():
    models=json.loads((HERE/'registry.json').read_text(encoding='utf-8'))
    assert len(models)==COUNT
    for key,lo,hi,*_ in CHAPTERS:
        a=json.loads((HERE/key/'models.json').read_text(encoding='utf-8'))
        q=json.loads((HERE/key/'questions.json').read_text(encoding='utf-8'))
        for t,r in zip(a,q,strict=True):
            n=t['n']
            assert models[n]==dict(phase=START+n,chapter=key,parent=None if n==0 else START,question=r['question'],**t)
            assert max(abs(x) for x in model_delta(t))<25_000_000  # safe integer arithmetic
    return models
def write(dest,name,rows):
    with (dest/name).open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader();writer.writerows(rows)
def sphere(x,y):
    t=x*x+y*y
    return 2*x/(1+t),2*y/(1+t),(t-1)/(1+t)
def classify(X,Y,dx,dy):
    # X and Y, dx and dy all carry an integer factor 1000.
    score=dx*X+dy*Y
    plane=np.sign(score).astype(np.int8)
    x=X/1000.;y=Y/1000.;a=dx/1000.;b=dy/1000.
    A=sphere(-a,-b);B=sphere(a,b);xx,yy,zz=sphere(x,y)
    assert np.max(np.abs(xx*xx+yy*yy+zz*zz-1))<1e-12
    cos_a=xx*A[0]+yy*A[1]+zz*A[2]
    cos_b=xx*B[0]+yy*B[1]+zz*B[2]
    gap=cos_b-cos_a
    fact=8*(score/1e6)/((1+x*x+y*y)*(1+a*a+b*b))
    assert np.max(np.abs(fact-gap))<1e-12
    abst=np.abs(gap)<=1e-12
    sphere_sign=np.sign(np.where(abst,fact,gap)).astype(np.int8)
    disagreements=int(np.count_nonzero(sphere_sign!=plane))
    assert disagreements==0
    return plane,int(abst.sum()),int((abst & (score!=0)).sum()),disagreements
def counts(v):
    cc=int(np.count_nonzero(v>0));ww=int(np.count_nonzero(v<0))
    return cc,ww,len(v)-cc-ww
def validated_case(row,X,Y,sign,delta,condition):
    # One endpoint example retained as a plain numeric spot check per condition.
    i=(row['n']*917+32849)%N
    return dict(phase=row['phase'],case=row['n']*N+i,condition=condition,true=int(sign[i]),x_milli=int(X[i]),y_milli=int(Y[i]),choice=int(delta[i]))
def run(dest):
    dest.mkdir(exist_ok=True,parents=True)
    models=read_plan()
    label,l,u,v,j=np.unravel_index(np.arange(N,dtype=np.int64),(2,5,20,20,25))
    level=np.array(LEVELS,dtype=np.int64)[l]
    sign=2*label-1
    ex=25*level*(2*u-19)+40*(j-12)
    ey=25*level*(2*v-19)+40*(j-12)
    assert all(int((sign==s).sum())==50000 for s in [-1,1])
    stats=[];detail=[];pairs=[];ledger=[];example=[]
    for row in models:
        dx,dy=model_delta(row);n=row['n'];base=dict(n=n,phase=START+n)
        x=sign*dx;y=sign*dy
        X=x+ex;Y=y+ey
        packed=np.zeros(N,dtype='<u2')
        outcome={}
        cases=[(x,y),(X,Y),(X,y+ex),(X,np.zeros_like(x)),(X,np.where(v<4,0,Y)),(ex,ey)]
        for idx,(key,(xx,yy)) in enumerate(zip(KEYS,cases,strict=True)):
            ddy=0 if key=='first' else np.where(v<4,0,dy) if key=='drop' else dy
            delta,fallback,rescued,different=classify(xx,yy,dx,ddy)
            outcome[key]=r=delta*sign
            packed|=(delta+1).astype('<u2')<<(2*idx)
            cc,ww,tt=counts(r)
            levels=[]
            for L in LEVELS:
                a,b,c=counts(r[level==L]); assert a+b+c==20000
                levels.append(a)
                detail.append(dict(**base,condition=key,L=L,correct=a,wrong=b,ties=c))
            assert sum(levels)==cc
            if key=='null':assert cc==ww
            if key=='clean':assert cc==(N if dx or dy else 0)
            stats.append(dict(**base,condition=key,correct=cc,wrong=ww,ties=tt,
                correct_pct=f'{cc/1000:.3f}',decided_pct_correct=f'{100*cc/(cc+ww):.5f}' if cc+ww else 'NA',
                min_pct=f'{min(levels)/200:.3f}',max_pct=f'{max(levels)/200:.3f}',
                sphere_correct=cc,sphere_wrong=ww,sphere_ties=tt,plane_sphere_differences=different,
                near_zero_cosine_gaps=fallback,nonzero_scores_among_fallbacks=rescued))
            example.append(validated_case(row,xx,yy,sign,delta,key))
        first=outcome['first']
        co=outcome['ordinary']
        def number(a):return int(np.count_nonzero(a))
        for name in ('ordinary','shared','drop'):
            alt=outcome[name]
            gain=number((alt>0)&(first<=0));loss=number((alt<=0)&(first>0))
            assert gain-loss==number(alt>0)-number(first>0)
            pairs.append(dict(**base,condition=name,gained=gain,lost=loss,unchanged=N-gain-loss,
                   net=gain-loss,both_wrong_vs_first=number((alt<0)&(first<0)),
                   both_wrong_vs_ordinary=number((alt<0)&(co<0)),both_abstain_vs_first=number((alt==0)&(first==0))))
        data=packed.astype('<u2').tobytes()
        ledger.append(dict(**base,first_case=n*N,last_case=(n+1)*N-1,dx_milli=dx,dy_milli=dy,
                    sha256=hashlib.sha256(data).hexdigest(),decisions=base64.b64encode(zlib.compress(data,9)).decode('ascii')))
    assert verify(stats)
    write(dest,'scores.csv',stats);write(dest,'severity.csv',detail);write(dest,'paired.csv',pairs)
    write(dest,'cases.csv',ledger);write(dest,'examples.csv',example)
    more={}
    for name in ['ordinary','shared','drop']:
        block=[t for t in pairs if t['condition']==name]
        more[name]=[sum(k['net']>0 for k in block),sum(k['net']==0 for k in block),sum(k['net']<0 for k in block)]
    summary=dict(phase_count=COUNT,question_checks=404,indexed_cases=N*COUNT,conditions_per_case=len(KEYS),
        decision_pairs=N*COUNT*len(KEYS),first_case=0,last_case=N*COUNT-1,
        gain_tie_loss_vs_first=more,indistinguishable_clean=[row['n'] for row in stats if row['condition']=='clean' and row['ties']==N],
        disagreements=sum(x['plane_sphere_differences'] for x in stats),
        fallback_count=sum(x['near_zero_cosine_gaps'] for x in stats),
        nonzero_fallbacks=sum(x['nonzero_scores_among_fallbacks'] for x in stats),
        null_total_correct=sum(x['correct'] for x in stats if x['condition']=='null'),
        null_total_wrong=sum(x['wrong'] for x in stats if x['condition']=='null'),
        independent_count_triples=len(stats))
    (dest/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)
if __name__=='__main__':
    assert __debug__
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parents[1]/'results'/'outside_observer')

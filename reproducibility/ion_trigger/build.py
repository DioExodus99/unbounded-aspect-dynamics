"""Build 100,000 questions, ledgers, browse pages and fixed-example summaries."""
from pathlib import Path
import csv
import gzip
import hashlib
import sys
import subprocess
import numpy as np
from scipy.stats import binomtest
from models import ions,memory
from human import eeg,dreams,ROOT
from questions import START,NAMES,TITLE,STRESS,PARAMS,QUESTIONS,UNITS,explain

OUT = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT
dest = OUT/'results/ion_trigger'
pages = OUT/'phases'
dest.mkdir(exist_ok=True,parents=True)
pages.mkdir(exist_ok=True,parents=True)
rng = np.random.default_rng(305204)


def f(x):
    return '0' if abs(x)<1e-12 else f'{x:.12g}'


def table(name,rows):
    with (dest/name).open('w') as w:
        csv.writer(w,delimiter='\t',lineterminator='\n').writerows(rows)


def primary(data, anchors):
    vision=[['branch','train','test','sample','comparison','correct','n','exact_low','exact_high']]
    differences=[['branch','train','test','sample','comparison','wins','losses','ties','difference','low','high']]
    for b in [1,2]:
        for src in ['face','ring']:
            for dst in ['face','ring']:
                for fold in ['first15','other24']:
                    label = [NAMES[b],src,dst,fold]
                    z = [v[0] for k,v in data[b] if k[:5]==(33,67,src,dst,fold)]
                    assert len(z)==25
                    pos = np.array(z)[:,:,0]>0
                    for i in (range(7) if b==1 else [0,1,2,5,6]):
                        hits = int(pos[:,i].sum())
                        ci = binomtest(hits,len(pos)).proportion_ci()
                        vision.append(label+[QUESTIONS[b][i][1],hits,len(pos),f(ci.low),f(ci.high)])
                    for i,j in ([(6,0),(1,0),(2,0)] if b==1 else [(1,0),(1,2)]):
                        d = pos[:,i].astype(int)-pos[:,j].astype(int)
                        lo,hi = limits(d)
                        differences.append(label+[QUESTIONS[b][i][1]+' minus '+QUESTIONS[b][j][1],
                            (d>0).sum(),(d<0).sum(),(d==0).sum(),f(d.mean()),lo,hi])
    table('ordering.tsv',vision)
    table('paired.tsv',differences)
    dr=[['cohort','endpoint','episodes','yes','people','people_no','people_yes',
         'prior','context','joint','sphere','joint_minus_context','joint_lo','joint_hi',
         'sphere_minus_context','sphere_lo','sphere_hi','sphere_minus_joint','contrast_lo','contrast_hi']]
    for key,(x,support) in anchors.items():
        row = list(key)+support+list(map(f,x.mean(0)[[0,2,5,8]]))
        for i,j in [(5,2),(8,2),(8,5)]:
            d = x[:,i]-x[:,j]
            row.extend([f(d.mean()),*limits(d)])
        dr.append(row)
    table('reports.tsv',dr)


def limits(d):
    sample = rng.choice(d,size=(20000,len(d))).mean(1)
    return list(map(f,np.quantile(sample,[.025,.975])))


def chart(v,units):
    scale = np.array([10 if u in ('mV','kJ/mol','µV²') else 1 for u in units])
    a,b = (v/scale[:,None]).T
    r = a*a + b*b
    xyz = np.stack([2*a,2*b,r-1],axis=1)/(1+r[:,None])
    assert np.max(abs((xyz**2).sum(1)-1)) < 2e-13
    err = abs(xyz[:,:2]/(1-xyz[:,2:])*scale[:,None]-v)
    assert err.max()<1e-8
    assert np.all((np.sign(a-b)==np.sign(xyz[:,0]-xyz[:,1])) | (abs(a-b)<1e-12))
    return xyz,err.max()


def filename(n):
    return f'{n:06}-{n+999:06}.md'


def makepage(n,b):
    prev = f'[Previous]({filename(n-1000)}) · [Directory](README.md)'
    if n+1000 < START+100000:
        prev += f' · [Next]({filename(n+1000)})'
    return [f'# Phases {n:,}–{n+999:,} · {TITLE[b]}','',prev,'',
            f'[Results](../results/ion_trigger/README.md) · [Ledger](../results/ion_trigger/{NAMES[b]}.tsv.gz) · [Methods and question reader](../reproducibility/ion_trigger/README.md)','',
            ('Illustrative model.' if b in (0,4) else 'Secondary EEG analysis.')+
            ' Each block of ten starts with its parent. A and B are rounded. The ledger also tests '+STRESS[b]+'.',
            ('Lower error is better. Each ledger row includes the second stage or smoothing setting.' if b==3 else ''),'',
            '| Phase | Question | A | B | A − B | Units |','|---:|---|---:|---:|---:|---|']


def variants(anchors):
    it=dreams(anchors)
    for k,v in it:
        l,w=next(it)
        assert k[:6]==l[:6]
        if k[0]=='turku':
            assert (k[-2:],l[-2:])==((0,1),(0,4))
            yield k[:6], np.concatenate([v,w])
        else:
            assert (k[-2:],l[-2:])==((0,1),(1,1))
            yield k[:6], np.concatenate([w,v])


def make():
    anchors = {}
    data = []
    overview = [['section','phases','max_recovery_error','strict_sign_flips_under_stress']]
    links = []
    for b,it in enumerate([ions(),eeg('time'),eeg('space'),variants(anchors),memory()]):
        name=NAMES[b]
        cases = list(it)
        assert len(cases)==len(set(k for k,_ in cases))==2000
        data.append(cases)
        text=['\t'.join(['phase','root','q','setting','unit','A','B','delta','stress1','stress2','X','Y','Z']+
                          (['alt_A','alt_B','alt_delta','alt_stress1','alt_stress2'] if b==3 else []))]
        maxerr=flips=0
        for j,(key,v) in enumerate(cases):
            assert np.isfinite(v).all()
            base = START+b*20000+j*10
            if j%100==0:
                pg=base
                lines=makepage(pg,b)
                links.append(f'| [{pg:,}–{pg+999:,}]({filename(pg)}) | {TITLE[b]} |')
            delta = v[:,:,0]-v[:,:,1]
            coords,err = chart(v[0],UNITS[b])
            maxerr=max(maxerr,err)
            flips+=int((((delta[0] > 1e-10) & (delta[1:3].min(0)<-1e-10)) |
                        ((delta[0]<-1e-10)&(delta[1:3].max(0)>1e-10))).sum())
            for q in range(10):
                n = base+q
                a,c = v[0,q]
                numbers = [a,c,*delta[:3,q],*coords[q]]
                if b==3:
                    numbers.extend([*v[3,q],*delta[3:,q]])
                text.append('\t'.join([str(n),str(base),str(q+1),','.join(map(str,key)),
                                      UNITS[b][q],*map(f,numbers)]))
                _,la,lb=QUESTIONS[b][q]
                gap = a-c if abs(a-c)>1e-12 else 0
                lines.append(f'| {n} | {explain(b,q,key)} | {la} {a:.5g} | {lb} {c:.5g} | {gap:+.5g} | {UNITS[b][q]} |')
            if j%100==99:
                (pages/filename(pg)).write_text('\n'.join(lines)+'\n')
        overview.append([name,len(text)-1,f'{maxerr:.5g}',flips])
        (dest/(name+'.tsv.gz')).write_bytes(gzip.compress(('\n'.join(text)+'\n').encode(),mtime=0))
        print(name,len(text)-1,maxerr,flips,flush=True)
    table('audit.tsv',overview)
    primary(data,anchors)
    (dest/'directory.txt').write_text('\n'.join(links)+'\n')
    for name in ['alternatives','field']:
        with (dest/(name+'.tsv')).open('w') as fd:
            subprocess.run([sys.executable,'-B',str(Path(__file__).with_name(name+'.py'))],
                           stdout=fd,check=True)
    files=sorted(dest.glob('*.tsv*'))+[pages/filename(i) for i in range(START,START+100000,1000)]
    (dest/'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+
                                           str(p.relative_to(OUT))+'\n' for p in files))


if __name__=='__main__':
    make()

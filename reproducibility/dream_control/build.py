"""Build 100,000 questions, ledgers, browse pages and fixed-example summaries."""
from pathlib import Path
import csv
import gzip
import hashlib
import sys
import subprocess
import numpy as np
from analysis import survey,volition,onset,response,absence,ROOT
from anchors import summarize
from questions import START,KIND,NAMES,TITLE,STRESS,QUESTIONS,UNITS,explain

OUT = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT
dest = OUT/'results/dream_control'
pages = OUT/'phases'
dest.mkdir(exist_ok=True,parents=True)
pages.mkdir(exist_ok=True,parents=True)



def f(x):
    return '0' if abs(x)<1e-12 else f'{x:.12g}'


def table(name,rows):
    with (dest/name).open('w') as w:
        csv.writer(w,delimiter='\t',lineterminator='\n').writerows(rows)


def chart(v,units):
    scale = np.array([10000 if u=='people' else 1 for u in units])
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
            f'[Results](../results/dream_control/README.md) · [Ledger](../results/dream_control/{NAMES[b]}.tsv.gz) · [Methods and question reader](../reproducibility/dream_control/README.md)','',
            KIND[b]+'.'+
            ' Each block of ten starts with its parent. A and B are rounded. For the two sensitivity checks, '+STRESS[b]+'.',
            ['A means recognizing the dream. B means recognizing and influencing it. The paired counts here are scenarios.',
             'Use the [weight table](../results/dream_control/weights.tsv) to look up each row. Row 0 uses equal weights.',
             'Omit day 0 keeps all days. Missing credit is the assumed fraction of unusable reports containing the theme.',
             'DE, FR and NL are team weights relative to the US. Divide each credit by three. Internal answers are hypothetical.',
             'The ability rate is hypothetical in every row. Credits are assumptions, never observed control scores.'][b],
            '',
            '| Phase | Question | A | B | A − B | Units |','|---:|---|---:|---:|---:|---|']


def makepage(n,b):
    prev = f'[Previous]({filename(n-1000)}) · [Directory](README.md)'
    if n+1000 < START+100000:
        prev += f' · [Next]({filename(n+1000)})'
    return [f'# Phases {n:,}–{n+999:,} · {TITLE[b]}','',prev,'',
            f'[Results](../results/dream_control/README.md) · [Ledger](../results/dream_control/{NAMES[b]}.tsv.gz) · [Methods and question reader](../reproducibility/dream_control/README.md)','',
            KIND[b]+'.'+
            ' Each block of ten starts with its parent. A and B are rounded. For the two sensitivity checks, '+STRESS[b]+'.',
            ['A means recognizing the dream. B means recognizing and influencing it. The paired counts here are scenarios.',
             'Use the [weight table](../results/dream_control/weights.tsv) to look up each row. Row 0 uses equal weights.',
             'Omit day 0 keeps all days. Missing credit is the assumed fraction of unusable reports containing the theme.',
             'DE, FR and NL are team weights relative to the US. Divide each credit by three. Internal answers are hypothetical.',
             'The ability rate is hypothetical in every row. Credits are assumptions, never observed control scores.'][b],
            '',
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
    data = []
    overview = [['section','phases','max_recovery_error','strict_sign_flips_under_stress']]
    links = []
    for b,it in enumerate([survey(),volition(),onset(),response(),absence()]):
        name=NAMES[b]
        cases = list(it)
        assert len(cases)==len(set(k for k,_ in cases))==2000
        data.append(cases)
        text=['\t'.join(['phase','root','q','setting','unit','A','B','delta','stress1','stress2','X','Y','Z'])]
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
    summarize(dest,data)
    (dest/'directory.txt').write_text('\n'.join(links)+'\n')
    for name in ['scope','crossing']:
        with (dest/(name+'.tsv')).open('w') as fobj:
            subprocess.run([sys.executable,'-B',str(Path(__file__).with_name(name+'.py'))],
                           stdout=fobj,check=True)
    files=sorted(dest.glob('*.tsv*'))+[pages/filename(i) for i in range(START,START+100000,1000)]
    (dest/'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+
                                           str(p.relative_to(OUT))+'\n' for p in files))


if __name__=='__main__':
    make()

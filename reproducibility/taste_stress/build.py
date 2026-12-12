"""Create ordered pages, numeric ledgers and a small aggregate summary."""
import csv
import gzip
import io
import json
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t as student
from inputs import START, NAMES, GRID, LABELS, OUT, PANELS, RECIPES, load_live, sample
from models import compute, forecasts
from questions import ITEMS, ORIGINS, UNITS, STRESS

def clean(a):
    return 0. if abs(a)<1e-12 else float(a)


def lift(a,b):
    d=1+a*a+b*b
    x,y,z=2*a/d,2*b/d,(d-2)/d
    err=max(abs(a-x/(1-z)),abs(b-y/(1-z)),abs(x*x+y*y+z*z-1))
    assert err<1e-11 and np.sign(clean(a-b))==np.sign(clean(x-y))
    return x,y,z,err


def summarize(data,values):
    out={}
    for panel in PANELS:
        cases=[v for case,v in zip(GRID[0],values[0]) if case[0]==panel and case[1]=="Salty"]
        a=np.array(cases)[:,0,:2]
        shifts=np.round(a[:,0]-a[:,1],10)
        fixed=GRID[0].index((panel,"Salty",10,2))
        effect=values[0][fixed][0]
        losses=[]
        for recipe in RECIPES:
            z,cut=sample(data,1,(recipe,panel,"Salty",10,2))
            assert len(z)==50
            y,base,old,raw,sph,corr=forecasts(z,cut,.25)
            losses.append([(est-y)**2 for est in (base,old,raw,sph,corr)])
        byperson=np.mean(losses,axis=0)
        delta=byperson[2]-byperson[3]
        half=student.ppf(.975,49)*delta.std(ddof=1)/np.sqrt(50)
        out[panel]=dict(phase=START+10*fixed,fixed=effect.tolist(),
            positive=int((shifts>0).sum()),zero=int((shifts==0).sum()),negative=int((shifts<0).sum()),
            min=shifts.min(),max=shifts.max(),mean_losses=byperson.mean(axis=1).tolist(),
            raw_minus_chord=[delta.mean(),delta.mean()-half,delta.mean()+half])
    for stage in (1,2):
        change=np.round([v[2,0]-v[2,1] for c,v in zip(GRID[2],values[2]) if c[4]==stage],12)
        # No timing dependence for this terminal reading: collapse the four lag copies.
        change=change.reshape(-1,4)
        assert np.max(np.ptp(change,axis=1))==0
        a=change[:,0]
        out["stages"+str(stage)]=[int((a<0).sum()),int((a==0).sum()),int((a>0).sum())]
    return out


def build(path,base):
    pages=base/"phases"
    dest=base/OUT
    pages.mkdir(exist_ok=True,parents=True)
    dest.mkdir(exist_ok=True,parents=True)
    data=load_live(path)
    allvalues=[]
    for f,name in enumerate(NAMES):
        values=[]
        sets=[]
        for k,args in enumerate(GRID[f]):
            four,n=compute(f,args,data)
            assert four.shape==(10,4) and np.isfinite(four).all()
            values.append(four)
            sets.append(n)
        allvalues.append(values)
        rows=[]
        for k,(params,scores,n) in enumerate(zip(GRID[f],values,sets)):
            root=START+10000*f+10*k
            for j,(q,left,right) in enumerate(ITEMS[f]):
                a,b,c,d=scores[j]
                x,y,z,err=lift(a,b)
                question=q+" ("+LABELS[f].format(*params)+")?"
                rows.append(dict(phase=root+j,parent=ORIGINS[f] if j==0 else root,
                    branch=name,case=k,setting=json.dumps(params,separators=(",",":")),n_paired=n or "",
                    question=question,unit=UNITS[f][j],left=left,right=right,A=clean(a),B=clean(b),
                    difference=clean(a-b),check3=clean(c),check4=clean(d),X=x,Y=y,Z=z,error=err))
        assert len(set(x["question"] for x in rows))==10000
        for s in [0,5000]:
            buf=io.StringIO()
            writer=csv.DictWriter(buf,fieldnames=rows[0],delimiter="\t",lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows[s:s+5000])
            (dest/f"{name}_{s//5000+1}.tsv.gz").write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
        for s in range(0,10000,1000):
            first=rows[s]["phase"]
            last=first+999
            prev="104955-105204" if first==START else f"{first-1000}-{first-1}"
            nav=f"[Previous]({prev}.md) · [Directory](README.md)"
            if last<START+99999:
                nav+=f" · [Next]({last+1}-{last+1000}.md)"
            lines=[f"# Phases {first:,}–{last:,} · {name}","",nav,"",
                 f"[Study](../{OUT}/README.md) · [Ledger with all four checks](../{OUT}/{name}_{s//5000+1}.tsv.gz) · [Evidence and branch reader](../reproducibility/taste_stress/README.md)","",
                 ("Existing live reports." if f<2 else "Retrospective predictions." if f==8 else "Illustrative model.")+
                 " Each block starts with a parent. A and B are rounded. The ledger repeats A − B under these checks: "+STRESS[f]+".","",
                 "| Phase | Question | A | B | A − B |","|---:|---|---:|---:|---:|"]
            for r in rows[s:s+1000]:
                lines.append("| {phase} | {question} | {left} {A:.5f} | {right} {B:.5f} | {difference:+.5f} |".format(**r))
            (pages/f"{first}-{last}.md").write_text("\n".join(lines)+"\n")
        print(name,len(rows),sorted(set(sets)),max(r["error"] for r in rows),flush=True)
    (dest/"summary.json").write_text(json.dumps(summarize(data,allvalues),indent=1)+"\n")


if __name__=="__main__":
    build(Path(sys.argv[1]),Path(sys.argv[2]))

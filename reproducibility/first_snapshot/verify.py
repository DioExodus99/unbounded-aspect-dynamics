"""Verify scores independently from grouped 2×2 tables and test the public decision ledger."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

import numpy as np
from plan import CONTEXTS, FEATURES, FIRST, HERE, OUT, PERSP, ROOT, manifest, read


class Counts:
    def __init__(self, rows):
        def col(name): return np.array([int(r[name]) for r in rows])
        anchor,ion,water=col("anchor"),col("ion"),col("water")
        labels=np.column_stack([anchor,ion])
        assert len(np.unique(np.column_stack((labels,water)),axis=0))==len(rows)
        ids,first,self.member=np.unique(labels,return_index=True,return_inverse=True,axis=0)
        self.anchor,self.ion=ids.T
        self.n=col("count")[first]
        self.flags=col("contexts")[first]
        assert np.array_equal(self.n,np.bincount(self.member))
        self.feature=col("features")
        self.outcomes={"turnover":col("turnover_bits"),"exit":col("exit_bits")}
        assert np.all((self.outcomes["turnover"] & ~self.outcomes["exit"])==0)

    def cells(self,s):
        h=(50,100,200).index(s["horizon_ps"])
        y=self.outcomes[s["target"]]>>h&1
        f=self.feature>>tuple(FEATURES).index(s["feature"])&1
        unique=len(self.n)
        coded=(self.member*2+f)*2+y
        freq=np.bincount(coded,minlength=unique*4).reshape(unique,2,2)
        ix=tuple(CONTEXTS).index(s["context"])
        ctx=np.minimum(self.n,8)*2+(0 if ix==0 else (self.flags>>(ix-1))&1)
        return ctx,freq


def fit_cells(x,cells,training):
    joint=np.zeros((18,2,2))
    np.add.at(joint,x[training],cells[training])
    globalprob=(joint[:,:,1].sum()+.5)/(joint.sum()+1)
    base=np.full(18,globalprob)
    ordinary=np.zeros((18,2));sphere=ordinary.copy()
    for i,tab in enumerate(joint):
        if tab.sum():
            base[i]=(tab[:,1].sum()+.5)/(tab.sum()+1)
        for j,(neg,pos) in enumerate(tab):
            q=(pos+.5)/(pos+neg+1) if pos+neg else base[i]
            b=base[i]
            ordinary[i,j]=(q+b)/2
            sphere[i,j]=(1+np.sqrt(q*b)-np.sqrt((1-q)*(1-b)))/2
    return base,ordinary,sphere


def sse(probs,cells):
    return (cells[:,:,0]*probs**2+cells[:,:,1]*(1-probs)**2).sum(axis=1)


def group_rank(probs,cells):
    """Count every possible ordered positive/negative feature-type pair, including ties."""
    comparisons=cells[:,:,1].sum(1)*cells[:,:,0].sum(1)
    score=np.zeros(len(cells))
    for pos_bit in (0,1):
        for neg_bit in (0,1):
            diff=probs[:,pos_bit]-probs[:,neg_bit]
            score+=(np.sign(diff)+1)*.5*cells[:,pos_bit,1]*cells[:,neg_bit,0]
    good=comparisons>0
    score[good]/=comparisons[good]
    return score,good


def audit_series(s,p,other):
    x,cell=p.cells(s)
    early=p.anchor<32
    base,ordinary,sphere=fit_cells(x,cell,early)
    bl=sse(base[x,None],cell)
    ol=sse(ordinary[x],cell)
    sl=sse(sphere[x],cell)
    ranks,ok=group_rank(ordinary[x],cell)
    parity_gain=np.zeros(len(x))
    for g in (0,1):
        held=p.ion%2==g
        b,o,_=fit_cells(x,cell,early & ~held)
        parity_gain[held]=sse(b[x[held],None],cell[held])-sse(o[x[held]],cell[held])
    bo,oo,_=fit_cells(*other.cells(s),other.anchor<32)
    cross=sse(bo[x,None],cell)-sse(oo[x],cell)
    def metrics(lo,hi):
        mask=(p.anchor>=lo)&(p.anchor<hi)
        n=int(cell[mask].sum());e=int(cell[mask,:,1].sum());mix=int((mask&ok).sum())
        values=[(bl[mask]-ol[mask]).sum()/n, ranks[mask&ok].mean()-.5 if mix else None,
                (ol[mask]-sl[mask]).sum()/n,parity_gain[mask].sum()/n,cross[mask].sum()/n]
        return n,e,mix,values
    return [metrics(lo,lo+8) for lo in (32,40,48,56)],metrics(32,64)


def verify(out,inputs):
    sets={}
    for ion in ("Na","K"):
        raw=[r for i in range(4) for r in read(inputs/f"{ion}_{i}.tsv.gz")]
        for region in ("shell","cone"):
            sets[ion,region]=Counts([r for r in raw if r["region"]==region])
    plan=manifest()
    series,checks,qa=[read(out/(name+".tsv.gz")) for name in ("series","checks","perspectives")]
    assert (len(series),len(checks),len(qa))==(3000,12000,24000)
    assert read(HERE/"registered.tsv.gz")==[{k:str(v) for k,v in s.items()} for s in plan]
    primary=json.loads((out/"primary.json").read_text())
    cards={}
    for page in (out/"browse").glob("*.md"):
        body=page.read_text()
        phases=re.findall(r"(?ms)^## Phase (\d+)\n(.*?)(?=^## Phase |\Z)",body)
        ids={p for p,_ in phases}
        assert len(ids)==50 and not (ids & cards.keys())
        for phase,card in phases:
            assert all(ref in ids for ref in re.findall(r"\]\(#phase-(\d+)\)",card))
            cards[phase]=card
    assert len(cards)==3000
    for i in range(0,len(plan),5):
        s=plan[i];ion=s["species"];reg=s["region"]
        windows,pooled=audit_series(s,sets[ion,reg],sets["K" if ion=="Na" else "Na",reg])
        if i==0:
            n,e,g,v=pooled
            assert [n,e,g]==[primary[k] for k in ("test_waters","events","informative_groups")]
            assert np.allclose([v[0],v[1]+.5],[primary["brier_gain"],primary["concordance"]],atol=1e-12)
        for j in range(5):
            idx=i+j;r=series[idx];phase=str(FIRST+idx);card=cards[phase]
            assert all(r[k]==str(v) for k,v in plan[idx].items()) and r["question"] in card
            flags=[]
            for w,(n,e,g,values) in enumerate(windows):
                c=checks[idx*4+w];v=values[j]
                assert (c["phase"],int(c["window"]),int(c["water_cases"]),int(c["events"]),int(c["informative_groups"]))==(phase,w+1,n,e,g)
                assert (v is None and not c["value"]) or (v is not None and abs(float(c["value"])-v)<2e-11),(phase,w,v,c["value"])
                status=("insufficient" if min(e,n-e)<8 or n<50 or j==1 and g<8 else "pass" if v>1e-12 else "fail")
                assert c["status"]==status and (c["value"] or "undefined") in card,(phase,w,status,c)
                flags.append(status)
            verdict="yes" if set(flags)=={"pass"} else "no" if "fail" in flags else "undetermined"
            summary="four_pass" if set(flags)=={"pass"} else "four_fail" if set(flags)=={"fail"} else "incomplete" if "insufficient" in flags else "mixed"
            assert r["verdict"]==verdict and r["summary"]==summary and r["conclusion"] in card
            ux,uy,uz=[float(r["sphere_"+a]) for a in "xyz"]
            assert abs(ux*ux+uy*uy+uz*uz-1)<4e-12
            a,b=[round(8*c/(1-uz)) for c in (ux,uy)]
            assert int(r["code"])==9*a+b
            assert [("fail","pass","insufficient")[v] for n in (a,b) for v in divmod(n,3)]==flags
            perspectives=qa[idx*8:idx*8+8]
            assert tuple(q["perspective"] for q in perspectives)==PERSP
            assert all(q["phase"]==phase and q["question"] in card and q["answer"] in card for q in perspectives)
    for s in read(out/"summary.tsv"):
        subset=[r for r in series if s["field"]=="all" or r[s["field"]]==s["key"]]
        count=Counter(r["summary"] for r in subset)
        assert int(s["phases"])==len(subset)
        assert all(int(s[k])==count[k] for k in ("four_pass","four_fail","mixed","incomplete"))
    for line in (out/"SHA256SUMS").read_text().splitlines():
        digest,relative=line.split("  ")
        assert hashlib.sha256((out/relative).read_bytes()).hexdigest()==digest
    print("Verified 3,000 conclusions, 12,000 scores and supports, 24,000 perspective answers, sphere decoding, primary point estimates and file hashes.")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,default=OUT);ap.add_argument("--inputs",type=Path,default=OUT/"inputs")
    a=ap.parse_args();verify(a.output,a.inputs)

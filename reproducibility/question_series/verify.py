"""Recompute 12,000 metrics from the case ledger using row-wise arrays."""
import argparse
import csv
import gzip
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT=Path(__file__).resolve().parents[2]
OPS={"both":lambda x,z:x&z, "either":lambda x,z:x|z, "one":lambda x,z:x^z,
     "first_only":lambda x,z:x&~z, "second_only":lambda x,z:z&~x}


def read(p):
    with (gzip.open(p,"rt") if p.suffix==".gz" else p.open()) as f:
        return list(csv.DictReader(f,delimiter="\t"))


def compute(rows,a,b,op,target):
    masks=np.array([[False,False],[False,True],[True,False],[True,True]])
    gate=OPS[op](masks[:,0],masks[:,1])
    same=[(i,j) for i in range(4) for j in range(i) if gate[i]==gate[j]]
    panels=[]
    for X,Y in rows:
        code=2*X[:,a].astype(int)+X[:,b]
        g=OPS[op](X[:,a],X[:,b])
        y=Y[:,target]
        z=Y[:,1-target]
        other=np.delete(X,[a,b],axis=1).astype(int)@np.array([4,2,1])
        full=4*other+code
        def count(sel):
            return np.bincount(full[sel],minlength=32).reshape(8,4)
        N,H,Z,J=[count(v) for v in (np.ones(len(y),bool),y,z,y&z)]
        panels.append((code,g,y,N,H,Z,J))

    def check(v,n):
        return None if v is None else float(v),int(n)
    enrich=[]
    compress=[]
    for _,g,y,n,h,_,_ in panels:
        sizes=np.bincount(g.astype(int),minlength=2)
        hits=np.bincount(g[y].astype(int),minlength=2)
        diff=(hits/sizes)[1]-(hits/sizes)[0] if min(sizes)>=5 else None
        enrich.append(check(diff,min(sizes)))
        counts,events=n.sum(0),h.sum(0)
        enough=min(counts)>=5
        p=np.divide(events,counts,out=np.zeros(4),where=counts>0)
        gap=max(abs(p[i]-p[j]) for i,j in same) if enough else None
        compress.append(check(gap,min(counts)))
    raw,g,y,n,h,z,j=panels[1]
    overlap_counts=np.minimum(n[:,gate].sum(1),n[:,~gate].sum(1))
    mask=overlap_counts>=3
    covered=n[mask].sum()
    val=None
    if covered*2>=len(y) and mask.any():
        pc=h[mask][:,gate].sum(1)/n[mask][:,gate].sum(1)
        nc=h[mask][:,~gate].sum(1)/n[mask][:,~gate].sum(1)
        val=np.average(pc-nc,weights=overlap_counts[mask])
    enrich.append(check(val,covered))
    en=np.bincount(g.astype(int),minlength=2)
    eh=np.bincount(g[y].astype(int),minlength=2)
    floor=max(0,min(en)-1)
    val=None
    if floor>=5:
        # Fast endpoint argument. The smallest positive-group rate removes a success
        # when possible. The largest negative-group rate removes a failure when possible.
        small=(eh[1]-int(eh[1]>0))/(en[1]-1)
        large=(eh[0]-int(eh[0]==en[0]))/(en[0]-1)
        val=min(small-eh[0]/en[0],eh[1]/en[1]-large)
    enrich.append(check(val,floor))

    covered_patterns=np.zeros((8,4),bool)
    applicable=[]
    maxes=[]
    for i,k in same:
        idx=(n[:,i]>=5)&(n[:,k]>=5)
        applicable.append(any(idx))
        covered_patterns[idx,i]=True
        covered_patterns[idx,k]=True
        if any(idx):
            maxes.append(np.max(abs(h[idx,i]/n[idx,i]-h[idx,k]/n[idx,k])))
    covered=n[covered_patterns].sum()
    val=max(maxes) if all(applicable) and covered*2>=len(y) else None
    compress.append(check(val,covered))
    nn,hh=n.sum(0),h.sum(0)
    val=None
    if min(nn)>=5:
        p=hh/nn
        candidates=[]
        for bit in range(4):
            for delta in (-1,1):
                altered=p.copy()
                altered[bit]=np.clip(hh[bit]+delta,0,nn[bit])/nn[bit]
                candidates.extend(abs(altered[i]-altered[k]) for i,k in same)
        val=max(candidates)
    compress.append(check(val,min(nn)))

    spheres=[]
    for src,dst in (panels,panels[::-1]):
        _,gs,ys,*_=src
        _,gd,yd,*_=dst
        ns=np.bincount(gs.astype(int),minlength=2)
        h=np.bincount(gs[ys].astype(int),minlength=2)
        floor=min(*ns,*np.bincount(gd.astype(int),minlength=2))
        if floor<5:
            spheres.extend([check(None,floor)]*2)
            continue
        p=(h+.5)/(ns+1)
        q=(ys.sum()+.5)/(len(ys)+1)
        ordp=((p+q)/2)[gd.astype(int)]
        sp=((1-np.sqrt((1-p)*(1-q))+np.sqrt(p*q))/2)[gd.astype(int)]
        def losses(probs):
            return np.mean((probs-yd)**2),-np.mean(np.log(np.where(yd,probs,1-probs)))
        spheres.extend(check(l-r,floor) for l,r in zip(losses(ordp),losses(sp)))

    cs,gs,ys,*_=panels[0]
    ns=np.bincount(gs.astype(int),minlength=2)
    ws=(np.bincount(gs[ys].astype(int),minlength=2)+.5)/(ns+1)
    ref=(ys.sum()+.5)/(len(ys)+1)
    baseline=np.mean((ref-y)**2)
    floor=min(*ns,len(y))
    error=[(ws[g.astype(int)]-y)**2]
    floors=[floor]
    for bit in (1,2):
        sv,dv=(cs&bit)>0,(raw&bit)>0
        probs=[]
        for bval in (False,True):
            seen=sv==bval
            probs.append(np.mean(ws[gs[seen].astype(int)]) if any(seen) else .5)
        floors.append(min(floor,*(int((sv==v).sum()) for v in np.unique(dv))))
        error.append((np.array(probs)[dv.astype(int)]-y)**2)
    floors.append(min(floors[1:]))
    error.append(np.maximum(error[1],error[2]))
    erase=[check(baseline-np.mean(err) if n>=5 else None,n) for err,n in zip(error,floors)]

    bounds=[]
    for fine in (False,True):
        for _,g,y,n,h,z,j in panels:
            n,h,z,j=(v[:,gate] for v in (n,h,z,j))
            if not fine:
                n,h,z,j=(v.sum(keepdims=True) for v in (n,h,z,j))
            # Equivalent extremal construction: greedily match successes together, then
            # place as many primary successes as possible in companion failures instead.
            hi=np.minimum(h,z).sum()
            lo=(h-np.minimum(h,n-z)).sum()
            assert lo<=j.sum()<=hi
            width=(hi-lo)/h.sum() if h.sum()>=5 else None
            bounds.append(check(width,h.sum()))
    return dict(enrichment=enrich,compression=compress,sphere=spheres,erasure=erase,overlap=bounds)


def verify(out):
    prior=ROOT/"results/distinct_questions/case_ledger.tsv.gz"
    rows=defaultdict(list)
    for r in read(prior):
        rows[r["domain"],r["split"]].append((list(map(int,r["clues"])),list(map(int,r["outcomes"]))))
    arrays={k:tuple(np.array(c,bool) for c in zip(*v)) for k,v in rows.items()}
    reg=read(Path(__file__).with_name("registered.tsv.gz"))
    phases=read(out/"phases.tsv.gz")
    ck=read(out/"checks.tsv.gz")
    assert len(ck)==12000 and len(phases)==len(reg)==len({r["question"] for r in reg})==3000
    assert len({(r["phase"],r["check"]) for r in ck})==12000
    seen_rules=defaultdict(set)
    earlier=read(ROOT/"results/distinct_questions/tests.tsv")
    assert {r["question"] for r in earlier}.isdisjoint(r["question"] for r in phases)
    outputs={}
    for i,(t,r) in enumerate(zip(reg,phases)):
        phase=str(20173+i)
        assert r["phase"]==phase and all(t[k]==r[k] for k in t)
        d,a,b,op,y,m=r["domain"],int(r["a"]),int(r["b"]),r["rule"],int(r["target"]),r["method"]
        key=(d,a,b,op,y)
        if key not in outputs:
            pair=[arrays[d,s] for s in ("cal","eval")]
            if not y:
                X=np.concatenate([z[0] for z in pair])
                vec=OPS[op](X[:,a],X[:,b])
                if not seen_rules[d]:
                    for col in X.T:
                        seen_rules[d].update([col.tobytes(),(~col).tobytes()])
                assert vec.tobytes() not in seen_rules[d]
                seen_rules[d].update([vec.tobytes(),(~vec).tobytes()])
            outputs[key]=compute(pair,a,b,op,y)
        cs=ck[4*i:4*i+4]
        outcomes=[]
        for c,(v,n) in zip(cs,outputs[key][m]):
            assert c["phase"]==phase and int(c["support"])==n,(phase,c,n)
            if v is None:
                assert c["value"]==""
                status="insufficient"
            else:
                assert np.isclose(float(c["value"]),v,rtol=1e-11,atol=2e-13),(phase,c,v)
                if m in ("compression","overlap"):
                    passed=v<=.10+1e-14
                else:
                    passed=v>(1e-12 if m in ("sphere","erasure") else 1e-14)
                status="pass" if passed else "fail"
            assert c["result"]==status,(phase,c,v,status)
            outcomes.append(status)
        p,f=outcomes.count("pass"),outcomes.count("fail")
        label="four_pass" if p==4 else "four_fail" if f==4 else "mixed" if p and f else "incomplete"
        joint="yes" if p==4 else "no" if f else "undetermined"
        assert (r["summary"],r["compound"])==(label,joint)
        assert [int(r[s]) for s in ("passed","failed","insufficient")]==[p,f,4-p-f]
    codes=read(out/"sphere_codes.tsv.gz")
    assert len(codes)==3000
    for i,row in enumerate(codes):
        xyz=np.array([float(row[k]) for k in ("X","Y","Z")])
        assert abs(xyz@xyz-1)<1e-13 and row["phase"]==phases[i]["phase"]
        u,v=8*xyz[:2]/(1-xyz[2])
        pair=np.rint([u,v]).astype(int)
        assert np.max(abs(pair-[u,v]))<1e-12
        digits=[d for c in pair for d in divmod(c,3)]
        ordered=["fail","pass","insufficient"]
        assert [ordered[d] for d in digits]==[c["result"] for c in ck[4*i:4*i+4]]
        assert int(row["ordinary"])==sum(d*(3**k) for d,k in zip(digits,(3,2,1,0)))
    pages={p.stem:p.read_text() for p in (out/"browse").glob("*.md")}
    assert len(pages)==50
    blocks={}
    for page in pages.values():
        for match in re.finditer(r"(?ms)^## Phase (\d+)\n(.*?)(?=^## Phase |\Z)",page):
            k,block=match.groups()
            assert k not in blocks
            blocks[k]=block
    assert len(blocks)==3000
    for i,r in enumerate(phases):
        body=blocks[r["phase"]]
        assert r["question"] in body and r["conclusion"] in body
        assert all(c["evidence"] in body for c in ck[4*i:4*i+4])
        assert all(f"**{word}**" in body for word in ("Who","What","Where","Why","When","How","If","Can"))
    for s in read(out/"summary.tsv"):
        group=[r for r in phases if s["group"]=="all" or r[s["group"]]==s["value"]]
        assert int(s["phases"])==len(group)
        for field in ("four_pass","four_fail","mixed","incomplete"):
            assert int(s[field])==sum(r["summary"]==field for r in group)
        for field in ("yes","no","undetermined"):
            assert int(s[field])==sum(r["compound"]==field for r in group)
        for field in ("passed","failed","insufficient"):
            assert int(s[field+"_checks"])==sum(int(r[field]) for r in group)
    for line in (out/"SHA256SUMS").read_text().splitlines():
        sha,name=line.split("  ")
        assert hashlib.sha256((out/name).read_bytes()).hexdigest()==sha
    print("Verified 3,000 registered questions and conclusions, 12,000 independent metric/support recalculations, and 3,000 published cards.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=ROOT/"results/question_series")
    verify(p.parse_args().output)

"""Score calibration-routed question trees from the archived case panels."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import hashlib
import numpy as np
from plan import ROOT,LEDGER,DOMAINS,OPS,read

EPS=1e-12

@dataclass
class Check:
    status: str
    value: float|None
    support: int
    evidence: str

def result(v,s,detail,threshold=None):
    if v is None:
        return Check("insufficient",None,int(s),detail)
    ok=v>EPS if threshold is None else v>=threshold
    return Check("pass" if ok else "fail",float(v),int(s),detail)


@dataclass
class Sample:
    x: np.ndarray
    y: np.ndarray
    fold: np.ndarray

    def subset(self,m):
        return Sample(self.x[m],self.y[m],self.fold[m])


def samples():
    contacts={r["phase"]:r["who"] for r in read(ROOT/"results/focal_view/phases.tsv") if r["branch"]=="ion"}
    motors={r["phase"]:r["run"]+"/"+str(int(float(r["time_ns"]))//32) for r in read(ROOT/"results/pump_state/phases.tsv")}
    sleep={r["study"]+"/"+r["episode"]:r["study"]+"/"+r["person"] for r in read(ROOT/"results/dream_probe/features.tsv.gz")}
    draws={r["phase"]:r["draw"] for r in read(ROOT/"results/pair_lifetime/phases.tsv")}
    lookup={"contacts":contacts,"motor":motors,"sleep":sleep,"lifetime":draws}
    groups=defaultdict(list)
    for r in read(LEDGER):
        d,key=r["domain"],r["case"]
        unit=lookup[d][key] if d in lookup else key.split("/")[0] if d in ("vision","water") else key
        block=int.from_bytes(hashlib.sha256(f"{d}/{unit}".encode()).digest()[:4],"big")%4
        groups[d,r["split"]].append(([int(v) for v in r["clues"]],[int(v) for v in r["outcomes"]],block))
    out={}
    for (d,split),rows in groups.items():
        x,y,fold=map(np.asarray,zip(*rows))
        for target in range(2):
            out[d,target,split]=Sample(x,y[:,target],fold)
    return out


def counts(y,code):
    return np.bincount(code,minlength=4),np.bincount(code,weights=y,minlength=4).astype(int)


def forecasts(y,source,dest):
    n,h=counts(y,source)
    return ((h+.5)/(n+1))[dest],n[dest]


def crossfit(s,code):
    pred=np.zeros(len(code))
    support=np.zeros(len(code),int)
    for block in np.unique(s.fold):
        m=s.fold==block
        pred[m],support[m]=forecasts(s.y[~m],code[~m],code[m])
    return pred,support


def choose(s,codes):
    best=None
    for i,code in codes.items():
        p,n=crossfit(s,code)
        loss=np.mean((s.y-p)**2) if len(p) else 0.
        if best is None or loss<best[0]-EPS:
            best=loss,i,p,n
    return best[1:]


def gain(y,b,p,n,label,metric="brier",subset=None):
    if subset is not None:
        y,b,p,n=(v[subset] for v in (y,b,p,n))
    floor=min(len(y),int(np.min(n))) if len(y) else 0
    desc=f"{label}. Scored {len(y)} cases, minimum required support {floor}."
    if floor<5:
        return result(None,floor,desc)
    def loss(v):
        if metric=="brier":
            return np.mean((y-v)**2)
        if metric=="angle":
            return np.mean((np.arcsin(np.sqrt(v))-y*np.pi/2)**2)
        return -np.mean(np.where(y,np.log(v),np.log1p(-v)))
    left,right=loss(b),loss(p)
    return result(left-right,floor,f"{label}. N={len(y)}, baseline {left:.10g}, candidate {right:.10g}.")


def pooled(p,q,sphere):
    if sphere:
        return np.sin((np.arcsin(np.sqrt(p))+np.arcsin(np.sqrt(q)))/2)**2
    return (p+q)/2


def two_losses(y,base,candidate,support,freq):
    out=[]
    for mode in (False,True):
        b,p=(pooled(v,freq,mode) for v in (base,candidate))
        for metric in ("brier","log"):
            out.append(gain(y,b,p,support,("Sphere" if mode else "Ordinary")+" "+metric,metric))
    return out


def directional(c,e,third,others):
    cn,ch=counts(c.y,c.x[:,third])
    if min(cn[:2])==0:
        return [result(None,0,"A calibration clue level is absent; the direction is unknown.") for _ in range(4)],0
    sign=1 if ch[1]*cn[0]>=ch[0]*cn[1] else -1
    threshold=Fraction(1,10)
    def contrast(n,h):
        return sign*(Fraction(int(h[1]),int(n[1]))-Fraction(int(h[0]),int(n[0])))
    def raw(n,h):
        floor=min(n[:2])
        v=contrast(n,h) if floor>=5 else None
        return result(v,floor,f"Clue absent {h[0]}/{n[0]}, present {h[1]}/{n[1]}; direction {sign:+}.",threshold)
    en,eh=counts(e.y,e.x[:,third])
    covered=0
    weights=0
    numer=Fraction(0)
    idx=e.x[:,others[0]]*2+e.x[:,others[1]]
    for k in np.unique(idx):
        keep=idx==k
        n,h=counts(e.y[keep],e.x[keep,third])
        w=int(min(n[:2]))
        if w>=3:
            covered+=int(sum(n))
            weights+=w
            numer+=w*contrast(n,h)
    matched=result(numer/weights if weights and covered*2>=len(e.y) else None,covered,
                   f"Matched {covered}/{len(e.y)} evaluation cases on the two remaining clues.",threshold)
    floor=min(en[:2])
    vals=[]
    if floor>=5:
        for level in (0,1):
            for change in (-1,1):
                h=eh.copy()
                h[level]+=change
                if 0<=h[level]<=en[level]:
                    vals.append(contrast(en,h))
    bad=result(min(vals) if vals else None,floor,"Smallest directional difference after one feasible evaluation label flip.",threshold)
    return [raw(cn,ch),raw(en,eh),matched,bad],sign


def archive_tree(t,groups):
    d,y,a,b,op=(t[k] for k in ("domain","target","a","b","rule"))
    c,e=(groups[d,y,s] for s in ("cal","eval"))
    gate=lambda s:np.asarray(OPS[op])[2*s.x[:,a]+s.x[:,b]]
    gc,ge=gate(c),gate(e)
    names=DOMAINS[d].clues
    opts=[i for i in range(5) if i not in (a,b)]
    third,pc,nc=choose(c,{i:2*gc+c.x[:,i] for i in opts})
    bc,nb=crossfit(c,gc)
    be,ne=forecasts(c.y,gc,ge)
    pe,np_=forecasts(c.y,2*gc+c.x[:,third],2*ge+e.x[:,third])
    support=np.minimum(ne,np_)
    blocks=[gain(e.y,be,pe,support,f"Evaluation block {k}",subset=e.fold==k) for k in range(4)]
    lowest=min(z.support for z in blocks)
    detail="Four block gains "+", ".join("unscored" if z.value is None else f"{z.value:.7g}" for z in blocks)+"."
    worst=result(None if lowest<5 else min(z.value for z in blocks),lowest,detail)
    root=[gain(c.y,bc,pc,np.minimum(nc,nb),"Cross-fitted calibration"),
          gain(e.y,be,pe,support,"Evaluation"),gain(e.y,be,pe,support,"Evaluation angular loss","angle"),worst]
    nodes=[(root,f"Use third clue [{names[third]}].",third,None,"select")]
    leaves=[]
    for side in (1,0):
        cs,es=c.subset(gc==side),e.subset(ge==side)
        others=[i for i in opts if i!=third]
        children,sign=directional(cs,es,third,others)
        add=children[0].status=="pass"
        route="add" if add else "replace"
        desc=f"Third clue [{names[third]}], calibration direction {sign:+}. Next branch: {route}."
        nodes.append((children,desc,third,None,route))
        cbase,ebase=cs.x[:,third],es.x[:,third]
        def code(s,i):
            return 2*s.x[:,third]+s.x[:,i] if add else s.x[:,i]
        fourth,_,_=choose(cs,{i:code(cs,i) for i in others})
        base,bn=forecasts(cs.y,cbase,ebase)
        pred,pn=forecasts(cs.y,code(cs,fourth),code(es,fourth))
        checks=two_losses(es.y,base,pred,np.minimum(bn,pn),(sum(cs.y)+.5)/(len(cs.y)+1))
        leaves.append((checks,f"{route.capitalize()} using fourth clue [{names[fourth]}]. Third clue [{names[third]}].",
                       third,fourth,route))
    return nodes+leaves

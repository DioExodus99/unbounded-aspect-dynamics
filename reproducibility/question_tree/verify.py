"""Independent weighted-table calculation of the registered questions and their routes."""
import argparse
import hashlib
import re
from collections import Counter,defaultdict
from fractions import Fraction
from pathlib import Path
import numpy as np
from plan import ROOT,HERE,read,LEDGER

BITS=np.array([[int(x) for x in f"{j:05b}"] for j in range(32)])
TRUTH={"both":lambda a,b:a&b,"either":lambda a,b:a|b,"one":lambda a,b:a^b,
       "first_only":lambda a,b:a*(1-b),"second_only":lambda a,b:b*(1-a)}
TOL=1e-12


def ledger():
    src=read(LEDGER)
    targets=defaultdict(lambda: np.zeros((4,32,3),int))
    p={r["phase"]:r for r in read(ROOT/"results/pump_state/phases.tsv")}
    c={r["phase"]:r["who"] for r in read(ROOT/"results/focal_view/phases.tsv") if r["branch"]=="ion"}
    l={r["phase"]:r["draw"] for r in read(ROOT/"results/pair_lifetime/phases.tsv")}
    s={r["study"]+"/"+r["episode"]:r["study"]+"/"+r["person"] for r in read(ROOT/"results/dream_probe/features.tsv.gz")}
    for r in src:
        d,k=r["domain"],r["case"]
        if d=="motor":
            a=p[k]; unit=f"{a['run']}/{int(a['time_ns'])//32}"
        elif d=="contacts":unit=c[k]
        elif d=="lifetime":unit=l[k]
        elif d=="sleep":unit=s[k]
        elif d in ("vision","water"):unit=k.partition("/")[0]
        else:unit=k
        fold=int(hashlib.sha256((d+"/"+unit).encode()).hexdigest()[:8],16)%4
        targets[d,r["split"]][fold,int(r["clues"],2)]+=(1,int(r["outcomes"][0]),int(r["outcomes"][1]))
    return targets


def estimate(train,code):
    n,h=train.sum(axis=0).T
    ns=np.bincount(code,weights=n,minlength=4)
    hs=np.bincount(code,weights=h,minlength=4)
    return ((hs+.5)/(ns+1))[code],ns[code].astype(int)


def err(tab,p,loss):
    n,h=tab.T
    if loss=="brier":
        return (h-2*h*p+n*p*p).sum()
    if loss=="log":
        return -(h*np.log(p)+(n-h)*np.log(1-p)).sum()
    # Angular distance to zero and one from the two unit-circle coordinates.
    angle=np.arctan2(np.sqrt(p),np.sqrt(1-p))
    return ((n-h)*angle**2+h*(np.pi/2-angle)**2).sum()


def cv(cal,code):
    loss=0.
    minimum=int(cal[:,:,0].sum())
    for fold,dest in enumerate(cal):
        N=dest[:,0]
        if not N.any():continue
        p,counts=estimate(np.delete(cal,fold,axis=0),code)
        loss+=err(dest,p,"brier")
        minimum=min(minimum,int(counts[N>0].min()))
    return loss/max(1,cal[:,:,0].sum()),minimum


def pick(cal,options):
    best=None
    for i,code in options.items():
        score,n=cv(cal,code)
        if best is None or score<best[1]-TOL:best=i,score,n
    return best


def trial(train,dest,bcode,pcode,loss="brier",geom=None):
    b,nb=estimate(train,bcode)
    p,nn=estimate(train,pcode)
    tab=dest.sum(0)
    use=tab[:,0]>0
    support=int(min(tab[:,0].sum(),*nb[use],*nn[use])) if any(use) else 0
    if support<5:return None,support
    if geom:
        n,h=train.sum(axis=(0,1))
        prior=(h+.5)/(n+1)
        def pool(x):
            if geom=="ordinary":return (x+prior)/2
            return (1-np.sqrt((1-x)*(1-prior))+np.sqrt(x*prior))/2
        b,p=pool(b),pool(p)
    return (err(tab,b,loss)-err(tab,p,loss))/tab[:,0].sum(),support


def dif(tab,third):
    nn,hh=tab.sum(0).T
    return tuple((int(hh[third==side].sum()),int(nn[third==side].sum())) for side in (0,1))


def risk(groups):
    return Fraction(*groups[1])-Fraction(*groups[0])


def archive(root,pool):
    d,a,b,y=root["domain"],int(root["a"]),int(root["b"]),int(root["target"])+1
    cal,ev=(pool[d,k][:,:,[0,y]].copy() for k in ("cal","eval"))
    gate=TRUTH[root["rule"]](BITS[:,a],BITS[:,b])
    unused=[i for i in range(5) if i not in (a,b)]
    opts={i:gate*2+BITS[:,i] for i in unused}
    t,candidate,w=pick(cal,opts)
    baseline,w0=cv(cal,gate)
    floor=min(w,w0)
    checks=[(baseline-candidate if floor>=5 else None,floor),trial(cal,ev,gate,opts[t]),
            trial(cal,ev,gate,opts[t],"angle")]
    scores=[trial(cal,ev[k:k+1],gate,opts[t]) for k in range(4)]
    floor=min(n for v,n in scores)
    checks.append((min(v for v,n in scores) if floor>=5 else None,floor))
    nodes=[(checks,t,None,"select")]
    leaves=[]
    for state in (1,0):
        mask=(gate==state)[None,:,None]
        c,e=cal*mask,ev*mask
        feat=BITS[:,t]
        prev,now=dif(c,feat),dif(e,feat)
        remaining=[i for i in unused if i!=t]
        def rr(g):
            n=min(v[1] for v in g)
            return (orientation*risk(g) if n>=5 else None,n)
        if min(x[1] for x in prev)==0:
            vals=[(None,0)]*4
        else:
            orientation=1 if risk(prev)>=0 else -1
            vals=[rr(prev),rr(now)]
            group=2*BITS[:,remaining[0]]+BITS[:,remaining[1]]
            coverage=0
            wsum=0
            total=Fraction(0)
            for k in range(4):
                g=dif(e*(group==k)[None,:,None],feat)
                w=min(n for _,n in g)
                if w>=3:
                    coverage+=sum(n for _,n in g)
                    wsum+=w
                    total+=w*orientation*risk(g)
            vals.append((total/wsum if wsum and 2*coverage>=e[:,:,0].sum() else None,coverage))
            # The largest possible adverse shift is a single flip in one of the two groups.
            sup=min(n for _,n in now)
            largest=Fraction(0)
            if sup>=5:
                for i,(h,n) in enumerate(now):
                    lowering=(i==1)==(orientation==1)
                    if (h>0 if lowering else h<n):
                        largest=max(largest,Fraction(1,n))
                if largest:
                    low=orientation*risk(now)-largest
                else:
                    low=orientation*risk(now)+min(Fraction(1,n) for _,n in now)
            vals.append((low if sup>=5 else None,sup))
        add=vals[0][0] is not None and vals[0][0]>=Fraction(1,10)
        route="add" if add else "replace"
        nodes.append((vals,t,None,route))
        options={i:(2*feat+BITS[:,i] if add else BITS[:,i]) for i in remaining}
        fourth,_,_=pick(c,options)
        scores=[trial(c,e,feat,options[fourth],loss,geom)
                for geom in ("ordinary","sphere") for loss in ("brier","log")]
        leaves.append((scores,t,fourth,route))
    return nodes+leaves


def external(path):
    data=defaultdict(list)
    for row in read(path):
        r={k:int(v) for k,v in row.items() if k!="species"}
        r["g"]=min(r["old_cone"],r["new_cone"])>=2
        r["y"]=int(r["replacement"]>0)
        assert r["replacement"]==min(r["old_cone"],r["new_cone"])-r["shared_cone"]
        den=r["old_shell"]*r["new_shell"]
        theory=Fraction(r["old_cone"]*r["new_cone"]*r["shared_shell"],den) if den else 0
        r["excess"]=r["shared_cone"]-theory
        data[row["species"]].append(r)
    na=data["Na"]
    early=[r for r in na if r["pair"]<32]
    late=[r for r in na if r["pair"]>=32]
    ions=defaultdict(list)
    for r in late:ions[r["ion"]].append(r)
    def group(sub):
        return tuple((sum(r["y"] for r in sub if r["g"]==b),sum(r["g"]==b for r in sub)) for b in (0,1))
    def rawrate(sub):
        g=group(sub);n=min(k for _,k in g)
        return risk(g) if n>=5 else None,n
    checks=[rawrate(early),rawrate(late)]
    weights=[]
    worst=[]
    base=group(late)
    for cases in ions.values():
        g=group(cases);w=min(k for _,k in g)
        if w>=3:weights.append((risk(g),w,sum(k for _,k in g)))
        left=tuple((a-c,b-d) for (a,b),(c,d) in zip(base,g))
        worst.append((risk(left),min(k for _,k in left)))
    n=sum(z for _,_,z in weights)
    checks.append((sum(x*w for x,w,_ in weights)/sum(w for _,w,_ in weights) if 2*n>=len(late) and n else None,n))
    checks.append((min(v for v,_ in worst),min(s for _,s in worst)))
    nodes=[(checks,None,None,"transfer")]
    leaves=[]
    for flag in (1,0):
        get=lambda s:[r["excess"] for r in s if r["g"]==flag]
        def mean(v):
            return (sum(v)/len(v) if len(v)>=5 else None,len(v))
        vals=[mean(get(early)),mean(get(late))]
        mm=[mean(get(v)) for v in ions.values() if len(get(v))>=5]
        coverage=sum(n for _,n in mm)
        vals.append((sum(v for v,_ in mm)/len(mm) if mm and coverage*2>=len(get(late)) else None,coverage))
        parts=[mean(get([r for r in late if r["pair"]//8==k])) for k in range(4,8)]
        vals.append((min(x for x,_ in parts),min(n for _,n in parts)))
        nodes.append((vals,None,None,"identity"))
        train=[r for r in na if r["g"]==flag]
        dest=[r for r in data["K"] if r["g"]==flag]
        n=len(train);h=sum(r["y"] for r in train);base=(h+.5)/(n+1)
        bins={j:[r for r in train if (r["old_shell"]>=6)==j] for j in (False,True)}
        p={j:(sum(r["y"] for r in rows)+.5)/(len(rows)+1) for j,rows in bins.items()}
        counts=[len(bins[r["old_shell"]>=6]) for r in dest]
        f=min(len(dest),*counts)
        yy=np.array([r["y"] for r in dest]); pp=np.array([p[r["old_shell"]>=6] for r in dest])
        vals=[]
        for forecast in ((pp+base)/2,(1-np.sqrt((1-pp)*(1-base))+np.sqrt(pp*base))/2):
            left=np.where(yy,base,1-base);right=np.where(yy,forecast,1-forecast)
            vals.extend([(np.mean((yy-base)**2-(yy-forecast)**2),f),(np.mean(np.log(right/left)),f)])
        leaves.append((vals,None,None,"cross_species"))
    return nodes+leaves


def verify(out):
    plans=read(HERE/"registered.tsv.gz")
    phases=read(out/"series.tsv.gz")
    checks=read(out/"checks.tsv.gz")
    angles=read(out/"perspectives.tsv.gz")
    assert len(plans)==len(phases)==len({s["question"] for s in phases})==3000
    assert len(checks)==12000 and len(angles)==24000
    old=read(ROOT/"results/question_series/phases.tsv.gz")
    assert not ({s["question"] for s in old}&{s["question"] for s in phases})
    groups=ledger()
    shape=("Who","What","Where","Why","When","How","If","Can")
    collected=Counter()
    for offset in range(0,len(phases),5):
        root=phases[offset]
        nodes=external(out/"water_records.tsv.gz") if root["tree"]=="23473" else archive(root,groups)
        for k,(vals,third,fourth,choice) in enumerate(nodes):
            i=offset+k
            t=phases[i];p=int(t["phase"])
            assert p==23173+i and all(t[f]==v for f,v in plans[i].items())
            assert (t["third"],t["fourth"],t["route"])==tuple("" if v is None else str(v) for v in (third,fourth,choice))
            assert int(t["parent"])==(int(root["prior_phase"]) if k==0 else int(root["phase"])+(0,0,0,1,2)[k])
            assert t["children"]==(",".join(str(int(root["phase"])+z) for z in ((1,2),(3,),(4,),(),())[k]))
            statuses=[]
            for actual,(v,n),ck in zip(checks[i*4:i*4+4],vals,t["checks"].split(","),strict=True):
                assert actual["phase"]==str(p) and actual["check"]==ck and int(actual["support"])==n,(p,ck,n,actual)
                if v is None:
                    status="insufficient";assert not actual["value"]
                else:
                    assert abs(float(actual["value"])-float(v))<2e-12,(p,ck,v,actual)
                    passed=v>=Fraction(1,10) if k in (1,2) and root["tree"]!="23473" else v>1e-12
                    status="pass" if passed else "fail"
                assert status==actual["status"]
                statuses.append(status)
            yes,no=statuses.count("pass"),statuses.count("fail")
            summary="four_pass" if yes==4 else "four_fail" if no==4 else "mixed" if yes and no else "incomplete"
            assert t["summary"]==summary and t["compound"]==("no" if no else "yes" if yes==4 else "undetermined")
            xs=np.array([float(t[q]) for q in ("X","Y","Z")])
            assert abs(xs@xs-1)<1e-12
            ij=np.rint(8*xs[:2]/(1-xs[2])).astype(int)
            assert int(t["ordinary_code"])==9*ij[0]+ij[1]
            assert [("fail","pass","insufficient")[digit] for z in ij for digit in divmod(z,3)]==statuses
            qa=angles[i*8:i*8+8]
            assert tuple(r["perspective"] for r in qa)==shape
            assert all(r["phase"]==str(p) and r["question"].endswith("?") and r["answer"] for r in qa)
            assert qa[1]["answer"]==t["question"] and t["conclusion"] in qa[3]["answer"]
            collected.update(statuses)
    body={}
    for path in (out/"browse").glob("*.md"):
        for p,block in re.findall(r"(?ms)^## Phase (\d+)\n(.*?)(?=^## Phase |\Z)",path.read_text()):
            assert p not in body
            body[p]=block
    assert len(body)==3000
    assert all(r["question"] in body[r["phase"]] and r["answer"] in body[r["phase"]] for r in angles)
    assert all(r["evidence"] in body[r["phase"]] for r in checks)
    for r in read(out/"summary.tsv"):
        group=[t for t in phases if r["group"]=="all" or t[r["group"]]==r["value"]]
        assert len(group)==int(r["phases"])
        for f in ("four_pass","four_fail","mixed","incomplete","yes","no","undetermined"):
            assert int(r[f])==sum(q["summary"]==f or q["compound"]==f for q in group)
    for line in (out/"SHA256SUMS").read_text().splitlines():
        sha,name=line.split("  ");assert hashlib.sha256((out/name).read_bytes()).hexdigest()==sha
    print("Verified 600 connected trees, 3,000 routes and conclusions, 12,000 check scores and supports, 24,000 perspective questions and answers.",dict(collected))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=ROOT/"results/question_tree")
    verify(parser.parse_args().output)

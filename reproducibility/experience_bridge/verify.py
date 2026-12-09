"""Independent direct, cell-count, and grouped-regression recalculation of the release."""
import argparse
from collections import Counter,defaultdict
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import re
import statistics as st
import numpy as np
from scipy.stats import t as student
from plan import ROOT,OUT,HERE,EEG,PARENTS,read

EPS=1e-12


def angular(p,q):
    return (1-math.sqrt((1-p)*(1-q))+math.sqrt(p*q))/2


def inputs(out):
    r={};rt={}
    for row in read(out/"taste.tsv.gz"):
        i,b,k=map(int,(row["person"],row["block"],row["level"]))
        if row["log_rating"]:r[i,b,k]=float(row["log_rating"])
        if row["control_rt_g_l"]:rt[i]=float(row["control_rt_g_l"])
    assert len(r)==4351 and len(rt)==68
    return r,rt


def taste(t,ratings,rt):
    typ=t["domain"];s,a,b=map(int,(t["setting"],t["a"],t["b"]))
    def contrast(i):
        R=lambda block,lev:ratings[i,block,lev]
        if typ=="dose":return R(s,b)-R(s,a)
        if typ=="carrier_slope":return (R(2*s+1,b)-R(2*s+1,a))-(R(2*s,b)-R(2*s,a))
        if typ=="carrier_level":return R(2*s+1,a)-R(2*s,a)
        return (R(2*b+1,s)-R(2*b,s))-(R(2*a+1,s)-R(2*a,s))
    pairs=[]
    for i in sorted(rt):
        try:pairs.append((i,contrast(i)))
        except KeyError:continue
    d=dict(pairs);z=list(d.values());n=len(z);mid=st.median
    avg=st.fmean
    groups=[[i for i in d if i%2==g] for g in (1,0)]
    v1=[(avg(z),n),(mid(z),n),(sum(v>0 for v in z)/n,n),
        (min(avg([v for j,v in d.items() if j!=i]) for i in d),n)]
    ntrim=n//10;sort=sorted(z)
    v2=[(avg(d[i] for i in g),len(g)) for g in groups]+[(avg(sort[ntrim:n-ntrim]),n),(mid(z),n)]
    v3=[]
    for g,cut in ((list(d),.1),(groups[0],.1),(groups[1],.1),(list(d),.25)):
        v3.append((min(sum(d[i]>cut for i in g),sum(d[i]<-cut for i in g)),len(g)))
    v4=[];v5=[]
    for tr,te in (groups,groups[::-1]):
        med=mid(rt[i] for i in tr);q=(sum(d[i]>0 for i in tr)+.5)/(1+len(tr))
        T={b:[i for i in tr if (rt[i]>med)==b] for b in (0,1)}
        p={b:(sum(d[i]>0 for i in h)+.5)/(1+len(h)) for b,h in T.items()}
        for sphere in (False,True):
            ds=[]
            for i in te:
                f=p[rt[i]>med];v=angular(f,q) if sphere else (f+q)/2;y=int(d[i]>0)
                ds.append((y-q)**2-(y-v)**2)
            v4.append((avg(ds),len(te)))
        for kind in (0,1):
            center=(avg if kind==0 else mid)([d[i] for i in tr])
            v5.append((avg(d[i]**2-(d[i]-center)**2 if kind==0 else abs(d[i])-abs(d[i]-center) for i in te),len(te)))
    return [v1,v2,v3,v4,v5]


def panels():
    p=defaultdict(list)
    for r in read(ROOT/"results/question_tree/water_records.tsv.gz"):
        s,n,c,d=[int(r[col]) for col in ("old_shell","new_shell","old_cone","new_cone")]
        p["water",r["species"]].append((int(r["ion"]),(s>=6,n>=6,c>=2,d>=2,s>0 and 3*c>=s,n>0 and 3*d>=n),
                    (min(c,d)-int(r["shared_cone"])>0,int(r["shared_cone"])>0,d>c)))
    for r in read(ROOT/"results/dream_probe/features.tsv.gz"):
        if r["length"]=="8" and r["report"] in ("0","1","2"):
            p["sleep",r["study"]].append((int(r["person"]),tuple(float(r[k]) for k in EEG),
                                          tuple(r["report"]==z for z in ("2","1","0"))))
    return p


def panel(t,p):
    typ=t["domain"];a,b,yy=map(int,(t["a"],t["b"],t["target"]))
    raw=p[typ,t["setting"]]
    def cells(group):
        src=[x for i,x,y in raw if group==2 or i%2==group]
        cond=lambda x,j:bool(x[j]) if typ=="water" else x[j]>cuts[j]
        cuts={j:st.median(x[j] for x in src) for j in (a,b)}
        data=defaultdict(lambda:np.zeros((4,2),int))
        for i,x,y in raw:
            code=2*cond(x,a)+cond(x,b);data[i][code]+=(1,int(y[yy]))
        return data
    d=cells(2)
    def aggregate(d,g=2):return sum(m for i,m in d.items() if g==2 or i%2==g)
    def diff(t,ia,ib):
        n,h=t[ia].sum(0);N,H=t[ib].sum(0);return (h/n-H/N if min(n,N)>0 else None,min(n,N))
    pair=lambda t:diff(t,[3],[0,1,2])
    root=[pair(aggregate(d,g)) for g in (2,1,0)]
    comparable=[v for v,n in map(pair,d.values()) if n>=2]
    root.append((st.fmean(comparable),len(comparable)))
    united=aggregate(d)
    pat=[diff(united,[3],[i]) for i in (2,1,0)]
    both=[diff(aggregate(d,g),[3],[i]) for g in (0,1) for i in (0,1,2)]
    pat.append((min(v for v,n in both),min(n for v,n in both)))
    one=[];two=[];geo=[]
    for g in (1,0):
        data=cells(g);fit=aggregate(data,g);ev=aggregate(data,1-g)
        def probs(codes):
            values=[]
            for j in range(4):
                n,h=fit[[c==codes[j] for c in codes]].sum(0)
                values.append((h+.5)/(n+1))
            return np.array(values)
        def sc(p,log):
            n=ev[:,0];h=ev[:,1]
            return ((-np.log(p)*h-np.log1p(-p)*(n-h)) if log else ((1-p)**2*h+p**2*(n-h))).sum()/sum(n)
        q=(sum(fit[:,1])+.5)/(sum(fit[:,0])+1)
        gate=probs((0,0,0,1));po=(q+gate)/2;ps=np.array([angular(v,q) for v in gate])
        for dest,base,new in ((one,probs((0,0,1,1)),probs((0,1,2,3))),(two,probs((0,1,0,1)),probs((0,1,2,3))),
                              (geo,po,ps)):
            for log in (False,True):
                dest.append((sc(base,log)-sc(new,log),sum(ev[:,0])))
    return [root,one,two,pat,geo]


def sim_validate(setting,truth,rate):
    # Solve the centered regression from the four counts in each person/stratum.
    rng=np.random.default_rng(26173+100*setting+int(truth))
    pX=np.array([.2,.8])[None,None,:,None];state=np.array([-.15,.15])[None,None,:,None]
    est=[];hw=[];naive=[]
    for _ in range(8):
        x=(rng.uniform(size=(64,32,2,16))<pX)
        p=min(.75,max(.25,rate))+state+(.24 if truth else 0.)*(x-pX)
        y=rng.uniform(size=x.shape)<p
        nx=x.sum(3);ny=y.sum(3);nxy=(x&y).sum(3)
        numer=(nxy-nx*ny/16).sum(2);den=(nx-nx**2/16).sum(2)
        B=numer.sum(1)/den.sum(1)
        se=np.sqrt(np.sum((numer-B[:,None]*den)**2,1)*32/31)/den.sum(1)
        est.extend(B);hw.extend(student.ppf(.975,31)*se)
        N=nx.sum((1,2));Y=ny.sum((1,2));XY=nxy.sum((1,2))
        naive.extend(XY/N-(Y-XY)/(32*32-N))
    B=np.array(est);W=np.array(hw);v=.24 if truth else 0
    return [(abs(B.mean()-v),512),(np.mean((B-W>0)|(B+W<0)),512),(np.mean((B-W<=v)&(v<=B+W)),512),
            (np.mean(B[:256]-W[:256]>0),256) if truth else (abs(np.mean(naive))-abs(np.mean(B)),512)]


def bridge(t,ratings):
    b,k=map(int,(t["setting"],t["a"]))
    water=read(ROOT/"results/question_tree/water_records.tsv.gz")
    def freq(seq):
        seq=list(seq);return Fraction(sum(seq),len(seq)),len(seq)
    x= [freq(int(z["replacement"])>0 for z in water if z["species"]=="Na" and (int(z["pair"])>=32)==late)[0] for late in (1,0)]
    y=[freq(v>math.log(10) for (i,g,j),v in ratings.items() if b==g and k==j and (h==2 or i%2==h)) for h in (2,1,0)]
    def extreme(x,y,high):
        intersection=min(x,y) if high else max(0,x-(1-y))
        return (intersection-x*y)/(x*(1-x))
    v0=[(0,y[0][1]),(0,0),(0,0),(0,y[0][1])]
    v1=[(extreme(x[i],y[j][0],False),y[j][1]) for i,j in ((0,0),(1,0),(0,1),(0,2))]
    v2=[(1,3),(extreme(x[0],y[0][0],False),1),(extreme(x[0],y[0][0],True),1),(0,1)]
    idx=(int(t["tree"])-26173)//5
    return [v0,v1,v2,sim_validate(idx,True,float(y[0][0])),sim_validate(idx,False,float(y[0][0]))]


def decision(domain,k,j,v):
    if domain=="bridge":
        if k==0:return False
        if k==2:return [v==1,v<0,v>0,v==0][j]
        if k>=3:return (v<=.02, v>=.80 if k==3 else v<=.08,.90<=v<=.99,v>=.80 if k==3 else v>=.10)[j]
        return v>0
    if domain in ("water","sleep"):return v>(EPS if k in (1,2,4) else 0)
    if k==0:return v>(.5 if j==2 else 0)
    if k==1:return v>.1
    return v>(EPS if k in (3,4) else 0)


def verify_navigation(out):
    """Resolve output links against the replay and historical links against the archive."""
    out = out.resolve()

    @lru_cache(maxsize=None)
    def headings(path):
        return set(re.findall(r"(?m)^## Phase (\d+)$", path.read_text()))

    for page in [out / "README.md", *sorted((out / "browse").glob("*.md"))]:
        for href, phase in re.findall(r"\]\(([^)#]*)#phase-(\d+)\)", page.read_text()):
            target = (page.parent / href).resolve() if href else page
            if not target.is_relative_to(out):
                target = (OUT / page.relative_to(out).parent / href).resolve()
            assert phase in headings(target), (page.name, href, phase)


def verify(out):
    r,rt=inputs(out);p=panels();series=read(out/"series.tsv.gz");checks=read(out/"checks.tsv.gz");qa=read(out/"perspectives.tsv.gz")
    plan=read(HERE/"registered.tsv.gz")
    assert len(plan)==len(series)==len({z["question"] for z in series})==3000 and len(checks)==12000 and len(qa)==24000
    for i in range(0,len(series),5):
        t=series[i];domain=t["domain"]
        vals=bridge(t,r) if domain=="bridge" else panel(t,p) if domain in ("water","sleep") else taste(t,r,rt)
        for k,group in enumerate(vals):
            j=i+k;s=series[j];phase=str(26173+j)
            assert s["phase"]==phase and all(s[key]==val for key,val in plan[j].items())
            if k:assert int(s["parent"])==int(t["tree"])+PARENTS[k]
            flags=[]
            for m,(value,n) in enumerate(group):
                c=checks[4*j+m];assert c["phase"]==phase and int(c["support"])==n,(phase,c["check"],n,c["support"])
                assert math.isclose(float(c["value"]),float(value),abs_tol=2e-10,rel_tol=2e-10),(phase,c,value)
                yes=decision(domain,k,m,value)
                expected="pass" if yes else "fail"
                assert c["status"]==expected,(phase,c,value)
                flags.append(expected)
            n=flags.count("pass");summary="four_pass" if n==4 else "four_fail" if n==0 else "mixed"
            assert s["summary"]==summary and s["compound"]==("yes" if n==4 else "no")
            xyz=[float(s["sphere_"+d]) for d in "xyz"];assert abs(sum(v*v for v in xyz)-1)<2e-10
            bits=[round(8*v/(1-xyz[2])) for v in xyz[:2]]
            assert 9*bits[0]+bits[1]==int(s["ordinary_code"])
            assert [("fail","pass","insufficient")[d] for b in bits for d in divmod(b,3)]==flags
            qq=qa[8*j:8*j+8];assert [z["perspective"] for z in qq]==["Who","What","Where","Why","When","How","If","Can"]
            assert all(z["phase"]==phase and z["question"].endswith("?") and z["answer"] for z in qq)
    allcards={}
    for path in (out/"browse").glob("*.md"):
        for phase,body in re.findall(r"(?ms)^## Phase (\d+)\n(.*?)(?=^## Phase |\Z)",path.read_text()):
            assert phase not in allcards
            allcards[phase]=body
    verify_navigation(out)
    assert len(allcards)==len(series)
    assert all(z["evidence"] in allcards[z["phase"]] for z in checks)
    assert all(z["answer"] in allcards[z["phase"]] and z["question"] in allcards[z["phase"]] for z in qa)
    for z in read(out/"summary.tsv"):
        group=[s for s in series if z["group"]=="all" or s[z["group"]]==z["key"]]
        assert int(z["phases"])==len(group)
        for f in ("four_pass","four_fail","mixed","incomplete","yes","no","undetermined"):
            assert int(z[f])==sum(f in (s["summary"],s["compound"]) for s in group)
    head=json.loads((out/"headline.json").read_text())
    ds=[r[i,0,8]-r[i,0,1] for i in range(1,69)];mu=st.fmean(ds)
    err=student.ppf(.975,len(ds)-1)*st.stdev(ds)/math.sqrt(len(ds))
    assert np.allclose(head["paired_t_95"],[mu-err,mu+err]) and head["positive"]==sum(v>0 for v in ds)
    for line in (out/"SHA256SUMS").read_text().splitlines():
        digest,name=line.split("  ");assert hashlib.sha256((out/name).read_bytes()).hexdigest()==digest
    print("Verified 600 trees, 3,000 conclusions, 12,000 independent metric and support calculations, 24,000 perspective answers and the human paired interval.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",type=Path,default=OUT)
    verify(p.parse_args().output)

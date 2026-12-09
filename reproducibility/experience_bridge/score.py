"""Case-level calculations for the sensory, molecular, identification and design branches."""
from dataclasses import dataclass
from fractions import Fraction
from collections import Counter
import math
import numpy as np
from scipy.stats import trim_mean,t as student

from plan import ROOT,OUT,EEG,read

EPS=1e-12

@dataclass(frozen=True)
class Check:
    name:str
    status:str
    value:float|None
    support:int
    evidence:str


def ck(name,val,passed,n,note):
    return Check(name,"insufficient" if val is None else "pass" if passed else "fail",
                 None if val is None else float(val),int(n),note)


def pos(name,val,n,note,threshold=0):
    return ck(name,val,val is not None and val>threshold,n,note)


def pool(p,q,sphere):
    if sphere:return np.sin((np.arcsin(np.sqrt(p))+np.arcsin(np.sqrt(q)))/2)**2
    return (p+q)/2


def rates(y,ids,test):
    n=np.bincount(ids,minlength=4)
    h=np.bincount(ids,weights=y,minlength=4)
    return ((h+.5)/(n+1))[test],n[test]


def loss(y,p,name):
    if name=="Brier":return float(np.mean((y-p)**2))
    return -float(np.mean(np.where(y,np.log(p),np.log1p(-p))))


def load(tastefile):
    rat=np.full((68,8,8),np.nan);rt=np.full(68,np.nan)
    for r in read(tastefile):
        i=int(r["person"])-1
        if r["log_rating"]:rat[i,int(r["block"]),int(r["level"])-1]=float(r["log_rating"])
        if r["control_rt_g_l"]:rt[i]=float(r["control_rt_g_l"])
    water=read(ROOT/"results/question_tree/water_records.tsv.gz")
    sleep=read(ROOT/"results/dream_probe/features.tsv.gz")
    panels={}
    for species in ("Na","K"):
        values=[r for r in water if r["species"]==species]
        def array(key):return np.array([int(r[key]) for r in values])
        a,b,u,v=[array(k) for k in ("old_shell","new_shell","old_cone","new_cone")]
        X=np.column_stack((a>=6,b>=6,u>=2,v>=2,(a>0)&(3*u>=a),(b>0)&(3*v>=b)))
        Y=np.column_stack((array("replacement")>0,array("shared_cone")>0,v>u))
        panels["water",species]=X,Y,array("ion")
    for study in ("oudiette","turku"):
        subset=[r for r in sleep if r["length"]=="8" and r["study"]==study and r["report"] in ("0","1","2")]
        X=np.array([[float(r[k]) for k in EEG] for r in subset])
        yy=np.array([int(r["report"]) for r in subset])
        panels["sleep",study]=X,np.column_stack((yy==2,yy==1,yy==0)),np.array([int(r["person"]) for r in subset])
    return rat,rt,panels,water


def contrasts(t,rat):
    s,a,b,typ=t["setting"],t["a"],t["b"],t["domain"]
    if typ=="dose":return rat[:,s,b-1]-rat[:,s,a-1]
    if typ=="carrier_slope":
        v=rat[:,:,b-1]-rat[:,:,a-1];return v[:,2*s+1]-v[:,2*s]
    if typ=="carrier_level":return rat[:,2*s+1,a-1]-rat[:,2*s,a-1]
    v=rat[:,:,s-1];return (v[:,2*b+1]-v[:,2*b])-(v[:,2*a+1]-v[:,2*a])


def taste_tree(t,ratings,rt):
    allv=contrasts(t,ratings);ok=np.isfinite(allv)
    v=allv[ok];who=(np.arange(68)+1)[ok];threshold=rt[ok];odd=who%2==1;n=len(v)
    def stat(label,arr,func,margin=0):
        value=float(func(arr)) if len(arr)>=8 else None
        return pos(label,value,len(arr),f"Paired people {len(arr)}; criterion > {margin:g}.",margin)
    root=[stat("Paired mean",v,np.mean),stat("Paired median",v,np.median),
          stat("Fraction strictly positive",v,lambda z:(z>0).mean(),.5),
          stat("Worst leave-one-person mean",v,lambda z:(z.sum()-z.max())/(len(z)-1)) if n>=9 else ck("Worst leave-one-person mean",None,False,n,"Fewer than eight after omission.")]
    sizes=[stat("Odd-person mean",v[odd],np.mean,.10),stat("Even-person mean",v[~odd],np.mean,.10),
           stat("10% trimmed mean",v,lambda z:trim_mean(z,.1),.10),stat("Pooled median",v,np.median,.10)]
    heter=[]
    for mask,cut,label in ((np.ones(n,bool),.1,"All ±0.10"),(odd,.1,"Odd ±0.10"),(~odd,.1,"Even ±0.10"),(np.ones(n,bool),.25,"All ±0.25")):
        z=v[mask];lo=int((z < -cut).sum());hi=int((z>cut).sum())
        heter.append(pos(label,min(lo,hi) if len(z)>=8 else None,len(z),f"{hi} above +{cut:g}; {lo} below −{cut:g}."))
    predict=[];magnitude=[]
    for source,dest,tag in ((odd,~odd,"Odd to even"),(~odd,odd,"Even to odd")):
        tr=source & np.isfinite(threshold);te=dest & np.isfinite(threshold)
        if tr.any() and te.any():
            cut=np.median(threshold[tr])
            p,s=rates(v[tr]>0,(threshold[tr]>cut).astype(int),(threshold[te]>cut).astype(int))
            q=((v[tr]>0).sum()+.5)/(tr.sum()+1)
            floor=int(s.min())
        else:floor=0
        for sph in (False,True):
            label=tag+(" sphere" if sph else " ordinary")
            if min(tr.sum(),te.sum())<8 or floor<3:predict.append(ck(label,None,False,floor,"Insufficient people or fitted threshold bins."));continue
            baseline=loss(v[te]>0,q,"Brier");candidate=loss(v[te]>0,pool(p,q,sph),"Brier")
            predict.append(pos(label,baseline-candidate,te.sum(),f"Baseline {baseline:.8g}, candidate {candidate:.8g}; minimum fitted bin {floor}.",EPS))
        for mode in ("Squared","Absolute"):
            label=tag+" "+mode.lower()
            if min(source.sum(),dest.sum())<8:magnitude.append(ck(label,None,False,min(source.sum(),dest.sum()),"Insufficient split."));continue
            z=v[dest];pred=np.mean(v[source]) if mode=="Squared" else np.median(v[source])
            baseline,err=(np.mean(z**2),np.mean((z-pred)**2)) if mode=="Squared" else (np.mean(abs(z)),np.mean(abs(z-pred)))
            magnitude.append(pos(label,baseline-err,len(z),f"Baseline error {baseline:.8g}, candidate {err:.8g}.",EPS))
    return [root,sizes,heter,predict,magnitude]


def panel_tree(t,panels):
    X,Y,units=panels[t["domain"],t["setting"]]
    x=X[:,[t["a"],t["b"]]];y=Y[:,t["target"]].astype(int)
    odd=units%2==1;allmask=np.ones(len(y),bool)
    def bits(m):return x>np.median(x[m].astype(float),axis=0) if t["domain"]=="sleep" else x
    raw=bits(allmask);gate=raw.all(axis=1);code=2*raw[:,0].astype(int)+raw[:,1]
    def delta(mask,first,second,label,minimum=5):
        a=y[mask&first];b=y[mask&second];n=min(len(a),len(b))
        v=float(a.mean()-b.mean()) if n>=minimum else None
        return pos(label,v,n,f"{a.sum()}/{len(a)} versus {b.sum()}/{len(b)}.")
    root=[delta(mask,gate,~gate,l) for mask,l in ((allmask,"Pooled rate difference"),(odd,"Odd units"),(~odd,"Even units"))]
    by=[]
    for i in np.unique(units):
        q=delta(units==i,gate,~gate,"Within unit",2)
        if q.value is not None:by.append(q.value)
    root.append(pos("Equal-unit matched difference",np.mean(by) if len(by)>=3 else None,len(by),f"{len(by)} eligible of {len(np.unique(units))} units."))
    patterns=[delta(allmask,code==3,code==i,"11 versus "+label) for i,label in ((2,"10"),(1,"01"),(0,"00"))]
    subgroup=[delta(m,code==3,code==i,"group") for m in (odd,~odd) for i in (0,1,2)]
    floor=min(r.support for r in subgroup)
    patterns.append(pos("Worst across both unit halves",min(r.value for r in subgroup) if floor>=5 else None,floor,"Smallest of six subgroup contrasts."))
    out=[[],[],[]]
    for m,d,tag in ((odd,~odd,"Odd to even"),(~odd,odd,"Even to odd")):
        xx=bits(m);both=2*xx[:,0].astype(int)+xx[:,1];gg=xx.all(axis=1).astype(int)
        basefreq=(y[m].sum()+.5)/(m.sum()+1)
        for mode in range(3):
            if mode==2:
                p,s=rates(y[m],gg[m],gg[d]);ba=pool(p,basefreq,False);cand=pool(p,basefreq,True);support=s
            else:
                old=xx[:,mode].astype(int);ba,n0=rates(y[m],old[m],old[d]);cand,n1=rates(y[m],both[m],both[d]);support=np.minimum(n0,n1)
            floor=min(support,default=0)
            for metric in ("Brier","Log"):
                name=tag+" "+metric
                if d.sum()<5 or floor<3:
                    out[mode].append(ck(name,None,False,floor,f"Used bin minimum {floor}; evaluation N={d.sum()}."));continue
                b=loss(y[d],ba,metric);p=loss(y[d],cand,metric)
                out[mode].append(pos(name,b-p,d.sum(),f"Reference {b:.8g}, candidate {p:.8g}; minimum fitted bin {floor}.",EPS))
    return [root,out[0],out[1],patterns,out[2]]


def bounds(x,y):
    lo=max(Fraction(0),x+y-1);hi=min(x,y)
    diff=lambda j: j/x-(y-j)/(1-x)
    return lo,hi,diff(lo),diff(hi)


def simulator(index,truth,q):
    rng=np.random.default_rng(26173+100*index+int(truth))
    hazard=np.array([.2,.8])[None,None,:,None]
    u=np.array([-.15,.15])[None,None,:,None]
    records=[]
    for batch in range(8):
        shape=(64,32,2,16)
        x=(rng.random(shape)<hazard).astype(float)
        p=np.clip(q,.25,.75)+u+(.24 if truth else 0)*(x-hazard)
        assert p.min()>=0 and p.max()<=1
        y=(rng.random(shape)<p).astype(float)
        xx=x-x.mean(3,keepdims=True);yy=y-y.mean(3,keepdims=True)
        den=(xx*xx).sum((1,2,3));beta=(xx*yy).sum((1,2,3))/den
        psi=(xx*(yy-xx*beta[:,None,None,None])).sum((2,3))
        se=np.sqrt((32/31)*(psi*psi).sum(1))/den
        naive=(x*y).sum((1,2,3))/x.sum((1,2,3))-((1-x)*y).sum((1,2,3))/(1-x).sum((1,2,3))
        records.extend(zip(beta,se,naive))
    return np.array(records)


def bridge_tree(t,rat,water,tastefile=OUT/"taste.tsv.gz"):
    ids=np.arange(1,69)
    v=rat[:,t["setting"],t["a"]-1]
    obs=np.isfinite(v)
    na=[r for r in water if r["species"]=="Na"]
    subset=lambda late:[int(r["replacement"])>0 for r in na if (int(r["pair"])>=32)==late]
    freq=lambda z:Fraction(int(sum(z)),len(z))
    x=freq(subset(True));y=freq(v[obs]>math.log(10))
    lo,hi,minrd,maxrd=bounds(x,y)
    # Only common source-qualified trial keys can license a joint observation.
    people=[r for r in read(tastefile) if int(r["block"])==t["setting"] and int(r["level"])==t["a"] and r["log_rating"]]
    human_keys={("Zhang",r["person"],r["block"],r["level"]) for r in people}
    molecular_keys={("NavMs",r["species"],r["ion"],r["frame"]) for r in na}
    shared=human_keys & molecular_keys
    measured=[r for r in people if r.get("replacement","")!=""]
    distinct=len({r["replacement"] for r in measured})
    independent_feasible=lo<=x*y<=hi
    root=[ck("Human local hydration column",len(measured),bool(measured),len(people),"Human records with an observed cone-replacement value at this dose and carrier."),
          ck("Shared trial links",len(shared),bool(shared),len(shared),"Intersection of source-qualified observed trial keys; the archive supplies no crosswalk."),
          ck("Within-dose joint variation recorded",distinct,distinct>=2,len(measured),"Distinct observed replacement states on the same human rating records."),
          ck("Exclude independent joint table",int(not independent_feasible),not independent_feasible,obs.sum(),"Exact product joint checked against both feasible marginal bounds.")]
    lows=[]
    for name,xx,subset_mask in (("Late sodium; all people",x,obs),("Early sodium; all people",freq(subset(False)),obs),
                        ("Odd people",x,obs&(ids%2==1)),("Even people",x,obs&(ids%2==0))):
        yy=freq(v[subset_mask]>math.log(10))
        j,k,a,b=bounds(xx,yy)
        lows.append(pos(name,a,subset_mask.sum(),f"Hypothetical risk-difference range [{float(a):.7g}, {float(b):.7g}]. Marginals {xx} and {yy}."))
    def cells(j):return (j,x-j,y-j,1-x-y+j)
    exact=all(min(cells(j))>=0 and sum(cells(j))==1 and cells(j)[0]+cells(j)[1]==x and cells(j)[0]+cells(j)[2]==y for j in (lo,hi,x*y))
    witness=[ck("All three margins conserved",int(exact),exact,3,f"Replacement marginal {x}; report marginal {y}."),
             ck("Negative witness",minrd,minrd<0,1,f"Joint lower endpoint {lo}."),
             ck("Positive witness",maxrd,maxrd>0,1,f"Joint upper endpoint {hi}."),
             ck("Zero witness",0,True,1,f"Independent joint probability {x*y}.")]
    sim=[]
    for truth in (True,False):
        arr=simulator((t["tree"]-26173)//5,truth,float(y))
        beta,se,naive=arr.T;effect=.24 if truth else 0
        hw=student.ppf(.975,31)*se
        bias=beta.mean()-effect;cov=np.mean(abs(beta-effect)<=hw);detect=np.mean(abs(beta)>hw)
        c=[ck("Absolute mean bias",abs(bias),abs(bias)<=.02,512,f"Mean adjusted difference {beta.mean():.7g}, truth {effect}."),
           ck("Detection rate" if truth else "False-positive rate",detect,detect>=.8 if truth else detect<=.08,512,"Two-sided clustered t interval excludes zero."),
           ck("95% interval coverage",cov,.90<=cov<=.99,512,"Fraction of intervals containing the generating coefficient.")]
        if truth:
            a=np.mean(beta[:256]>hw[:256]);c.append(ck("Positive detection in first half",a,a>=.8,256,"Lower interval endpoint above zero."))
        else:
            a=abs(naive.mean())-abs(beta.mean());c.append(ck("Bias reduction over naive model",a,a>=.10,512,f"Naive mean {naive.mean():.7g}; within-stratum mean {beta.mean():.7g}."))
        sim.append(c)
    return [root,lows,witness,*sim]

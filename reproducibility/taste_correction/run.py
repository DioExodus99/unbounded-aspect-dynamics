"""Deterministic design audit for UAD. No observations from people."""
from pathlib import Path
from itertools import product, combinations, permutations
from functools import lru_cache
import csv
import gzip
import io
import json
import math
import sys
import numpy as np
from scipy.special import expit
from scipy.stats import binom, betabinom

ROOT = Path(__file__).resolve().parents[2]
OUT = Path("results/taste_branches/correction")
START = 95205
FAMILIES = ["delivery", "choice", "missing", "repeats"]
SUBSETS = [
    list(product([.1,.2,.3,.4,.5], [0,.2,.4,.6,.8], [0,.25,.5,.75,1], [0,.01,.02,.05])),
    list(product(range(-2,3),range(-2,3),[-1,-.5,0,.5,1],[0,.5,1,2])),
    list(product([.50,.52,.55,.60,.65],[0,.025,.05,.075,.10],[.02,.05,.10,.15,.20],["HL","LH","first","second"])),
    list(product([12,24,36,48,72],[2,4,6,8],[0,.05,.15,.30,.50],[.52,.55,.60,.65,.70])),
]
LABELS = ["amplitude {}, carry {}, delay {} bins, line offset {}",
          "start {}, finish {}, interaction {}, position bias {}",
          "true rate {}, order shift {}, loss {} among {} choices",
          "{} people, {} trials each, correlation {}, true rate {}"]
PAIR = [("HL","LH"),("HH","LL"),("HH","LH"),("HL","LL"),("HH","HL"),("LH","LL")]
S = {"H":1,"L":-1}
Q = [
 [("How much salt falls in the six-bin capture for each mirror sample", "HL captured","LH captured"),
  ("Which start contrast survives compared with the intended gap","HL minus LH","programmed"),
  ("Could profiles with the same start differ before their endings","HH start","HL start"),
  ("Where does an earlier change persist when finishes match","HH finish","LH finish"),
  ("Does swapping physical lines alter the measured start contrast","swapped","original")],
 [("Would HL be chosen over LH more often than chance","HL vs LH","chance"),
  ("Holding the finish fixed, does the stronger start attract choices","start preference","chance"),
  ("Keeping the start fixed, is a stronger ending favored","finish preference","chance"),
  ("Across the two finishes, how much does preference for the stronger start change","H finish","L finish"),
  ("Can HH vs LL separate rules that agree on HL vs LH","HH vs LL","HL vs LH")],
 [("What bias results from pooling the recorded choices","observed","truth"),
  ("After weighting both orders equally, how much bias remains","order weighted","truth"),
  ("Even if every missing answer favored LH, would HL lead","lower bound","chance"),
  ("Could HL lead if every missing answer favored HL","upper bound","chance"),
  ("When HL trades places, do omission rates change","HL first","HL second")],
 [("How often does the calibrated test reject under this alternative versus its null","power","null rejection"),
  ("Ignoring correlation, how would apparent power change","calibrated","naive threshold"),
  ("Beyond one answer per person, what power do repeat trials add","repeated","one answer"),
  ("Which direction accounts for rejections under the alternative","toward HL","toward LH"),
  ("Does calibrated power reach the planning reference","power","reference")],
]
STRESS = ["half and twice the line offset", "target served first and second",
          "half and twice the omission probability", "half the correlation and halfway toward 0.50"]
# Parent offsets within each five-question group.
PARENT = [[-1,0,1,1,2],[-1,0,0,1,2],[-1,0,0,2,1],[-1,0,0,1,2]]
ORIGIN = ["46193","92967","46197","46177"]


def chart(a,b):
    d=1+a*a+b*b
    return 2*a/d,2*b/d,(d-2)/d


def zero(x):
    return 0.0 if abs(x)<1e-13 else float(x)


def physical(a,r,lag,g):
    def trace(code):
        x,y = (S[i] for i in code)
        state = 0.
        delta = []
        for v in (0,x,0,0,y,0):
            state = r*state + (1-r)*a*v
            delta.append(state)
        assert abs(sum(delta)+state*r/(1-r)-a*(x+y))<1e-12
        e=sum(delta[:3])-lag*delta[2]
        t=sum(delta)-lag*delta[5]
        return np.array([3+e,3+t-e])
    h,l,hh=map(trace,("HL","LH","HH"))
    u,v=(1+g)*h,(1-g)*l
    k=(1+g)*hh
    return [(u.sum(),v.sum()),(u[0]-v[0],2*a),(k[0],(1-g)*h[0]),
            (k[1],v[1]),((1-g)*h[0]-(1+g)*l[0],u[0]-v[0])]


def decision(b,c,h,q):
    def utility(code):
        x,y = (S[i] for i in code)
        return (b*x+c*y+h*x*y)/2
    def scores(position):
        return np.array([expit(utility(i)-utility(j)+position) for i,j in PAIR])
    def pack(z):
        u,v,s1,s2,f1,f2=z
        return [(u,.5),((s1+s2)/2,.5),((f1+f2)/2,.5),(s1,s2),(v,u)]
    first,second=scores(q),scores(-q)
    return pack((first+second)/2),pack(first),pack(second)


def missing(p,s,m,kind):
    wins,losses=[],[]
    for i,prob in enumerate([p+s,p-s]):
        lose_hl = kind in ("HL",["first","second"][i])
        wins.append(prob*(1-m if lose_hl else 1))
        losses.append((1-prob)*(1 if lose_hl else 1-m))
    total = np.add(wins,losses)
    return [(sum(wins)/sum(total),p),(np.mean(wins/total),p),
            (sum(wins)/2,.5),(1-sum(losses)/2,.5),(1-total[0],1-total[1])]


@lru_cache(None)
def counts(n,k,r,p):
    x = np.arange(k+1)
    if r==0 or k==1:
        pmf=binom.pmf(np.arange(n*k+1),n*k,p)
    else:
        z=1/r-1
        person=betabinom.pmf(x,k,p*z,(1-p)*z)
        pmf=np.array([1.])
        for _ in range(n):
            pmf=np.convolve(pmf,person)
    pmf=pmf/pmf.sum()
    assert abs(np.dot(pmf,np.arange(n*k+1))-n*k*p)<2e-9
    return pmf


@lru_cache(None)
def threshold(n,k,r):
    # Tail width, with zero representing an empty rejection region.
    return int(np.searchsorted(np.cumsum(counts(n,k,r,.5)),.025,side="right"))


def tails(probs,width):
    return float(probs[len(probs)-width:].sum()),float(probs[:width].sum())


def repeated(n,k,r,p):
    w=threshold(n,k,r)
    alt,base=counts(n,k,r,p),counts(n,k,r,.5)
    up,down=tails(alt,w)
    power=up+down
    size=sum(tails(base,w))
    naive=sum(tails(alt,threshold(n,k,0)))
    single=sum(tails(counts(n,1,0,p),threshold(n,1,0)))
    assert size <= .05+1e-10
    return [(power,size),(power,naive),(power,single),(up,down),(power,.8)]


def suite(f,args):
    if f==1:
        return decision(*args)
    fun = [physical,None,missing,repeated][f]
    k = 3 if f==0 else 2
    x=args[k]
    stress = [x,x/2,2*x if f!=3 else (x+.5)/2]
    return [fun(*args[:k],v,*args[k+1:]) for v in stress]


def produce(f):
    records=[]
    for case,args in enumerate(SUBSETS[f]):
        main,low,high=suite(f,args)
        root=START+2500*f+5*case
        for i,(q,left,right) in enumerate(Q[f]):
            a,b=main[i]
            x,y,z=chart(a,b)
            err=max(abs(x*x+y*y+z*z-1),abs(a-x/(1-z)),abs(b-y/(1-z)))
            assert err<1e-11 and np.sign(zero(a-b))==np.sign(zero(x-y))
            pa=PARENT[f][i]
            question=q+" ("+LABELS[f].format(*args)+")?"
            records.append(dict(phase=root+i,root=root,parent=ORIGIN[f] if pa<0 else root+pa,
                family=FAMILIES[f],setting=json.dumps(args,separators=(",",":")),question=question,
                unit="relative mass" if f==0 else "probability",A_label=left,B_label=right,
                A=zero(a),B=zero(b),difference=zero(a-b),check3=zero(low[i][0]-low[i][1]),
                check4=zero(high[i][0]-high[i][1]),sx=x,sy=y,sz=z,error=err))
    return records


def geometry():
    entries=[]
    for a,b in PAIR:
        x,y = [(S[i]-S[j])/2 for i,j in zip(a,b)]
        h=(S[a[0]]*S[a[1]]-S[b[0]]*S[b[1]])/2
        entries.append({"pair":a+"/"+b,"terms":[x,y,h],"sphere":chart(x,y)})
    checks=[]
    for i,j in combinations(entries,2):
        u,v,_=i["terms"]
        a,b,_=j["terms"]
        x,y,_=i["sphere"]
        X,Y,_=j["sphere"]
        assert np.sign(u*b-v*a)==np.sign(zero(x*Y-y*X))
        checks.append([i["pair"],j["pair"],u*b-v*a,x*Y-y*X])
    return dict(axes=entries,determinants=checks)


def export(base):
    output=base/OUT
    browse=base/"phases"
    output.mkdir(exist_ok=True,parents=True)
    browse.mkdir(exist_ok=True,parents=True)
    allrows=[]
    for f,name in enumerate(FAMILIES):
        rows=produce(f)
        allrows.extend(rows)
        buf=io.StringIO()
        writer=csv.DictWriter(buf,fieldnames=rows[0].keys(),delimiter="\t",lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        (output/(name+".tsv.gz")).write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
        for idx in range(0,len(rows),250):
            group=rows[idx:idx+250]
            start=group[0]["phase"]
            end=start+249
            nav=f"[Previous]({start-250:06}-{end-250:06}.md) · [Directory](README.md)"
            if end<START+9999:
                nav+=f" · [Next]({start+250:06}-{end+250:06}.md)"
            lines=[f"# Phases {start:,}–{end:,}","",nav,"",
                f"[Study](../{OUT}/README.md) · [Download {name} data](../{OUT}/{name}.tsv.gz) · [Read a branch](../reproducibility/taste_correction/README.md)","",
                f"Model calculations in {group[0]['unit']} units. C and D repeat A − B at {STRESS[f]}, respectively. Display rounded to five decimals.","",
                "| Phase | Question | A | B | A − B | C | D |","|---:|---|---:|---:|---:|---:|---:|"]
            for z in group:
                lines.append("| {phase} | {question} | {A_label} {A:.5f} | {B_label} {B:.5f} | {difference:+.5f} | {check3:+.5f} | {check4:+.5f} |".format(**z))
            (browse/f"{start:06}-{end:06}.md").write_text("\n".join(lines)+"\n")
    assert len(allrows)==len(set(r["question"] for r in allrows))==10000
    assert all(len(set(x["question"].split()[0] for x in allrows[i:i+5]))==5 for i in range(0,10000,5))
    (output/"sphere.json").write_text(json.dumps(geometry(),indent=1)+"\n")
    with (output/"thresholds.tsv").open("w") as stream:
        stream.write("N\tk\tcorrelation\tlargest_low\tsmallest_high\tnull_size\tnaive_null_size\n")
        for n,k,r in sorted(set(x[:3] for x in SUBSETS[3])):
            w=threshold(n,k,r)
            null=counts(n,k,r,.5)
            print(n,k,r,w-1,n*k-w+1,sum(tails(null,w)),sum(tails(null,threshold(n,k,0))),sep="\t",file=stream)
    orders=sorted(" ".join(t) for t in permutations("can sampling change taste".split()))
    assert len(set(orders))==24
    (output/"word_orders.txt").write_text("\n".join(orders)+"\n")
    print(len(allrows),"rows. Max chart residual",max(z["error"] for z in allrows))


if __name__=="__main__":
    export(Path(sys.argv[1]))

"""Exact predictive probabilities, empirical response scores and sharp dependence bounds."""
import csv
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import tempfile
from stories import make,save,PROFILES

DATA=Path(__file__).resolve().parents[2]/"results/assistant_comparison/source_origins"


def read(file):
    with (DATA/file).open() as handle:return {r["id"]:r for r in csv.DictReader(handle,delimiter="\t")}


def joint(a,t):
    cells=(t,a-t,a-t,1-2*a+t)
    assert min(cells)>=0 and sum(cells)==1 and cells[0]+cells[1]==cells[0]+cells[2]==a
    return cells


def posterior(a,b,t):
    # Enumerate both possible true sides and error indicators for all three observers.
    cells=joint(a,t)
    mass=[F(0),F(0)]
    for true in (0,1):
        for (x,y),w in zip(((1,1),(1,0),(0,1),(0,0)),cells):
            for z in (0,1):
                reports=tuple(true if hit else 1-true for hit in (x,y,z))
                if reports==(1,1,0):
                    mass[true]+=w*(b if z else 1-b)/2
    return mass[1]/sum(mass)


def winner(value,side,other):
    return side if value>F(1,2) else other if value<F(1,2) else "="


def run():
    import hashlib
    seed=DATA/"seed.txt"
    assert hashlib.sha256(bytes.fromhex(seed.read_text().strip())).hexdigest()=="d6beffdca0e06aeb83c57ffd83f67eca87ccc23b35c0d8cebbbf14a3de48c97f"
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        make(seed,root)
        assert all((DATA/n).read_bytes()==(root/n).read_bytes() for n in ("form.tsv","pairing.tsv"))
    src,keys,session=map(read,("form.tsv","pairing.tsv","session.tsv"))
    assert len(src)==len(keys)==len(session)==48 and src.keys()==keys.keys()==session.keys()
    profiles=[]
    for i,(k,n,h,m) in enumerate(PROFILES,1):
        a,b=F(k+1,n+2),F(h+1,m+2)
        own=posterior(a,b,a*a)
        copy=posterior(a,b,a)
        lo=max(F(0),2*a-1)
        sharpmax=posterior(a,b,lo)
        cutoff=b*(2*a-1)/(2*b-1)
        cutc=(cutoff-a*a)/(a*(1-a))
        assert own==a*a*(1-b)/(a*a*(1-b)+(1-a)**2*b)
        assert copy==a*(1-b)/(a*(1-b)+(1-a)*b)
        if lo<=cutoff<=a:assert posterior(a,b,cutoff)==F(1,2)
        profiles.append((i,f"{k}/{n}",f"{h}/{m}",a,b,own,copy,min(own,copy),max(own,copy),
                         lo,a,cutoff if lo<=cutoff<=a else "",cutc if 0<=cutc<=1 else "",copy,sharpmax))
    save(DATA/"model.tsv",("profile","pair_history","third_history","a","b","own","copy","copy_mix_min","copy_mix_max","t_min","t_max","feasible_t_tie","feasible_copy_fraction_tie","any_dependence_min","any_dependence_max"),profiles)
    totals=Counter()
    by_origin={}
    scored=[]
    paired={}
    for sid,r in src.items():
        profile=int(keys[sid]["profile"])
        side,other=r["two_reports"],r["third_report"]
        a,b,own,copy=profiles[profile-1][3:7]
        if r["second_origin"]=="withheld":
            target=winner(own,side,other) if winner(own,side,other)==winner(copy,side,other) else "?"
        else:target=winner(own if r["second_origin"]=="own" else copy,side,other)
        answer=session[sid]["choice"]
        # An independent per-inspection odds product checks the numerical threshold.
        oa,ob=a/(1-a),b/(1-b)
        ownrule=winner(oa**2/(oa**2+ob),side,other)
        copyrule=winner(oa/(oa+ob),side,other)
        analytic={"own":ownrule,"copy":copyrule,"withheld":ownrule if ownrule==copyrule else "?"}[r["second_origin"]]
        assert analytic==target
        preds={"session":answer,"two_votes":side,"best_individual":copyrule,"independence":ownrule,"origin_aware":analytic}
        for k,v in preds.items():totals[k]+=v==target
        count=by_origin.setdefault(r["second_origin"],[0,0]);count[0]+=answer==target;count[1]+=1
        paired.setdefault((profile,side),{})[r["second_origin"]]=(answer,target)
        scored.append((sid,profile,r["second_origin"],target,*preds.values()))
    check=Counter()
    for tests in paired.values():
        own,copy,missing=(tests[k] for k in ("own","copy","withheld"))
        if own[1]!=copy[1]:
            check["reversal_cases"]+=1
            check["both_reversed_correctly"]+=own[0]==own[1] and copy[0]==copy[1]
            check["correct_withheld_abstentions"]+=missing[0]==missing[1]=="?"
        else:
            check["stable_cases"]+=1
            check["all_stable_correctly"]+=all(x==y for x,y in tests.values())
    save(DATA/"scored.tsv",("id","profile","origin","target","session","two_votes","best_individual","independence","origin_aware"),scored)
    summary={"cases":len(src),"correct":dict(totals),"origin_correct_total":by_origin,"paired":dict(check)}
    (DATA/"probe_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(summary)


if __name__=="__main__":run()

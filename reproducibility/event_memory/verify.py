"""Independent exact reconstruction by enumerating all latent worlds."""
from collections import defaultdict
from csv import DictReader
from fractions import Fraction as F
from itertools import product
import json

from deck import DATA


def laws(a, p, q, j):
    low = max(F(0), p+q-1)
    high = min(p,q)
    t = (low,p*q,(p*q+high)/2,high)[j]
    cells = {(0,0):t, (0,1):p-t, (1,0):q-t, (1,1):1-p-q+t}
    distributions = [defaultdict(F) for _ in range(3)]
    for e,route,keep in product(range(2), repeat=3):
        weight = (a if keep else 1-a)/4
        for (werr,nerr), val in cells.items():
            w = e if keep else e^werr
            n = e if keep else e^nerr
            for law,(x,y) in zip(distributions,[(w,n),(w,w),(n,n)]):
                law[e,route,x^route,y] += weight*val
    assert all(sum(law.values())==1 and min(law.values())>=0 for law in distributions)
    return distributions


def diagnostic(one,two,fields):
    grouped = []
    for distribution in (one,two):
        table=defaultdict(F)
        for key,mu in distribution.items():
            table[tuple(key[i] for i in fields)]+=mu
        grouped.append(table)
    return sum(max(grouped[0][s],grouped[1][s]) for s in set(grouped[0])|set(grouped[1]))/2


def summarize(distributions,visible):
    split,working,note=distributions
    def rates(law):
        pc=hc=miss=F()
        for (e,r,b,h),w in law.items():
            pc+=w*(b==e^r)
            hc+=w*(h==e)
            miss+=w*(b!=e^r and h!=e)
        return pc,hc,miss
    pred,recall,joint=rates(split)
    context=(0,1) if visible else (0,)
    both=diagnostic(split,working,(*context,2,3))
    best=max(diagnostic(split,working,(*context,i)) for i in (2,3))
    return [(pred,rates(note)[0]),(recall,rates(working)[1]),(joint,(1-pred)*(1-recall)),
            (both,F(1,2)),(both,best)]


def intervention():
    # Two physically different programs share the same pre-edit joint error table.
    def run(split,edit):
        tab=defaultdict(F)
        for e,route,err,report_flip in product(range(2),repeat=4):
            weight=F(1,4)*(F(1,4) if err else F(3,4))*(F(1,4) if report_flip else F(3,4))
            original_log=e^err
            if split:
                stored_note=original_log^report_flip
            current=original_log^edit
            report=stored_note if split else current^report_flip
            tab[e,route,current^route,report]+=weight
        return tab
    table={}
    for edit in (0,1):
        s,u=run(True,edit),run(False,edit)
        table["flip" if edit else "sham"]={
            "best_single_episode_classifier":str(diagnostic(s,u,(0,1,2,3))),
            "total_variation":str(2*diagnostic(s,u,(0,1,2,3))-1),
            "split_recall_correct":str(sum(w for (e,_,_,h),w in s.items() if h==e)),
            "single_recall_correct":str(sum(w for (e,_,_,h),w in u.items() if h==e))}
        if not edit: assert s==u
    assert table["flip"]["single_recall_correct"]=="3/8"
    assert table["flip"]["split_recall_correct"]=="5/8"
    flips = {"split_prediction":0,"single_prediction":0,"split_recall":0,"single_recall":0}
    for event, route, original_error, report_error in product(range(2),repeat=4):
        original = event ^ original_error
        note = original ^ report_error
        for source in ("split","single"):
            sham = (original ^ route, note)
            edited = ((1-original) ^ route, note if source=="split" else (1-original) ^ report_error)
            flips[source+"_prediction"] += edited[0] != sham[0]
            flips[source+"_recall"] += edited[1] != sham[1]
    assert tuple(flips.values()) == (16,16,0,16)
    table["changed_across_16_matched_latent_worlds"]=flips
    return table


def verify():
    published=[]
    for i,file in enumerate(sorted(DATA.glob("phases_*.tsv"))):
        start=85205+250*i
        assert file.name==f"phases_{start}_{start+249}.tsv"
        with file.open() as h: batch=list(DictReader(h,delimiter="\t"))
        assert len(batch)==250
        published.extend(batch)
    count=0
    worked={}
    gains=[]
    for u,i,j,k in product(range(5),range(5),range(5),range(4)):
        a,p,q=F(u,4),F(4+i,8),F(4+j,8)
        dist=laws(a,p,q,k)
        for visible in (False,True):
            answers=summarize(dist,visible)
            gains.append(answers[-1][0]-answers[-1][1])
            if (u,i,j,k)==(0,2,2,1):
                worked["visible" if visible else "hidden"]={"first_phase":85205+count,
                    "components":[[str(x),str(y)] for x,y in answers]}
            for n,(x,y) in enumerate(answers):
                row=published[count]
                assert int(row["phase"])==85205+count
                assert row["parent"]==("design" if n==0 else str(85205+count-n))
                assert int(row["node"])==n+1
                assert [F(row[f]) for f in ("access","log_accuracy","note_accuracy")]==[a,p,q]
                assert row["error_law"]==["minimum","independent","midpositive","maximum"][k]
                assert row["observer_route"]==("visible" if visible else "hidden")
                assert [F(row[f]) for f in ("first","second","difference")]==[x,y,x-y]
                X,Y,Z=(F(row[field]) for field in ("X","Y","Z"))
                assert X*X+Y*Y+Z*Z==1 and (X/(1-Z),Y/(1-Z))==(x,y)
                count+=1
    assert len(published)==count==len({r['question'] for r in published})==5000
    result=dict(phases=count, settings=len(gains), settings_with_positive_paired_information=sum(g>0 for g in gains),
                worked=worked,intervention=intervention())
    (DATA/"verification.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))


if __name__=="__main__":
    verify()

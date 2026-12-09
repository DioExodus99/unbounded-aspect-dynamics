"""Recompute every external score from labeled oxygen IDs and origin-training counts."""
import argparse
from collections import defaultdict
from math import isclose, sqrt
from pathlib import Path
from statistics import fmean
from plan import OUT,read


def verify(directory,inputs):
    train=[r for shard in (0,1) for r in read(inputs/f"Na_{shard}.tsv.gz")]
    tagged=read(directory/"tagged_cases.tsv.gz")
    assert len({(r["region"],r["origin_frame"],r["ion"],r["water"]) for r in tagged})==len(tagged)
    expected=read(directory/"toyota.tsv")
    for row in expected:
        region=row["region"]
        bins=defaultdict(list)
        for r in train:
            if r["region"]!=region:continue
            n=min(int(r["count"]),8)
            f=int(r["features"])>>(0 if region=="cone" else 3)&1
            y=int(r["turnover_bits"])&1
            for key in ((),(n,),(n,f)):bins[key].append(y)
        def freq(key):
            ys=bins[key]
            return (sum(ys)+.5)/(len(ys)+1) if ys else freq(key[:-1])
        groups=defaultdict(list);briers=[[],[],[]]
        events=0
        for r in tagged:
            if r["region"]!=region or row["window"] not in ("all",r["window"]):continue
            n,f,y=min(8,int(r["start_count"])),int(r["clue_on"]),int(r["turnover"])
            a,b=freq((n,)),freq((n,f))
            ordinary=(a+b)/2
            sphere=(1+sqrt(a*b)-sqrt((1-a)*(1-b)))/2
            for losses,forecast in zip(briers,(a,ordinary,sphere)):
                losses.append((forecast-y)**2)
            groups[r["origin_frame"],r["ion"]].append((y,ordinary))
            events+=y
        ranks=[]
        for values in groups.values():
            plus=[p for y,p in values if y]
            minus=[p for y,p in values if not y]
            if plus and minus:
                ranks.append(fmean((1. if a>b else .5 if a==b else 0.) for a in plus for b in minus))
        assert int(row["waters"])==len(briers[0]) and int(row["events"])==events and int(row["mixed_groups"])==len(ranks)
        for key,vals in zip(("base_brier","ordinary_brier","sphere_brier"),briers):
            assert isclose(float(row[key]),fmean(vals),abs_tol=1e-12)
        assert (not ranks and not row["concordance"]) or isclose(float(row["concordance"]),fmean(ranks),abs_tol=1e-12)
        support=len(briers[0])>=50 and min(events,len(briers[0])-events)>=8
        assert row["brier_status"]==("insufficient" if not support else "pass" if fmean(briers[0])-fmean(briers[1])>1e-12 else "fail")
        assert row["rank_status"]==("insufficient" if len(ranks)<8 or not support else "pass" if fmean(ranks)>.5+1e-12 else "fail")
    print("Verified all ten external comparison rows from tagged cases and the original NavMs training counts.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--directory",type=Path,default=OUT/"transfer");p.add_argument("--inputs",type=Path,default=OUT/"inputs")
    a=p.parse_args();verify(a.directory,a.inputs)

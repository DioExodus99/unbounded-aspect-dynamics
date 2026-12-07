"""Independent recount of the 98 human phase pairs using the Python standard library."""
from collections import defaultdict
import argparse
import csv
from math import isclose
from pathlib import Path
from statistics import mean


def read(path,sep=","):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter=sep))


def check(inputs, results):
    phases = {int(row["phase"]):row for row in read(results/"phases.tsv","\t")}
    assert sorted(phases)==list(range(1253,1353))
    def pair(n, left, right):
        assert isclose(float(phases[n]["left"]),left,abs_tol=1e-7), n
        assert isclose(float(phases[n]["right"]),right,abs_tol=1e-7), n

    phase=1253
    for e,idcol in ((2,"subID"),(3,"Subject")):
        vals=defaultdict(list)
        for r in read(inputs/f"bar{e}.csv"):
            if r["cue type"] not in ("1","4"):
                continue
            f=int(r["probe type"])
            targ,period=("col",360) if f==1 else ("ori",180)
            a,b=float(r[targ]),float(r["response"])
            # Shortest distance to any of the three shifts of the target on its circle.
            err=min(abs(a+s*period-b) for s in (-1,0,1))
            vals[int(r[idcol]),f,r["cue type"]].append(err)
        for i in range(1,32):
            pair(phase,*(mean(vals[i,f,"1"])-mean(vals[i,f,"4"]) for f in (1,2)))
            phase+=1
    for e in (2,3):
        v=defaultdict(list)
        for r in read(inputs/f"word{e}.csv"):
            if r["congr"]=="NaN":
                continue
            v[int(r["subj"]),int(r["tdur"]),int(r["congr"])].append((float(r["levD"])==0,int(r["feat_acc"])))
        for i in range(1,19):
            def gain(k):
                return mean(mean(x[k] for x in v[i,d,1])-mean(x[k] for x in v[i,d,0]) for d in (12,24,36,48))
            pair(phase,gain(0),gain(1))
            phase+=1
    assert phase==1351
    table=read(results/"bar_cells.tsv","\t")
    def control(dim):
        rows=[r for r in table if r["experiment"]=="3" and r["dimension"]==dim]
        return mean(float(r["error"]) for r in rows if r["condition"]=="same_neutral")-mean(
            float(r["error"]) for r in rows if r["condition"]=="double")
    pair(1351,control("col"),control("ori"))
    m=read(results/"delayed_reader.tsv","\t")
    assert len(m)==len({r["card"] for r in m})==48 and sum(r["sparse_answer"]=="" for r in m)==24
    pair(1352,mean(r["full_answer"]==r["target"] for r in m),mean(r["sparse_answer"]==r["target"] for r in m))
    print("All 100 primary DNE pairs agree with the recount.")


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("results",type=Path)
    args=cli.parse_args()
    check(args.inputs,args.results)

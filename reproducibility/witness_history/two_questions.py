"""Test conditional independence for each single query and identification by the pair."""
import csv
from itertools import product
import json
import numpy as np
from verify import DATA, encode, tabulate


def follow():
    moves,shared,masks,features,outcomes=encode()
    settings=[]
    comparisons=0
    for p,q,r in product((1,3,5,7,9),(1,3,5,7,9),range(5)):
        weights=(np.where(moves[:,0],p,10-p)*np.where(moves[:,1],q,10-q)
                 *np.power(r,shared)*np.power(4-r,2-shared))
        grid=tabulate(features[1],outcomes[:,1],masks,weights)
        margins=grid.sum(axis=2)
        totals=margins.sum(axis=1)
        n=int(totals.sum())
        hits=margins.max(axis=1).sum()
        single=[]
        for bit in (8,4,2,1):
            yes=grid[:,:,np.arange(16)&bit!=0].sum(axis=2)
            assert np.array_equal(yes*totals[:,None], margins*yes.sum(axis=1)[:,None])
            comparisons+=len(grid)
            single.append((yes.max(axis=1)+(margins-yes).max(axis=1)).sum())
        double=0
        for m1,m2 in product((False,True),repeat=2):
            words=np.arange(16)
            selector=((words&8!=0)==m1)&((words&2!=0)==m2)
            double+=grid[:,:,selector].sum(axis=2).max(axis=1).sum()
        assert single==[hits]*4 and double==n
        settings.append(dict(p=p/10,q=q/10,r=r/4,baseline=hits/n,
                             best_one=max(single)/n,ask_M1_and_M2=double/n,gain=(double-hits)/n))
    with (DATA/"two_questions.tsv").open("w") as f:
        w=csv.DictWriter(f,fieldnames=settings[0],delimiter="\t",lineterminator="\n")
        w.writeheader()
        w.writerows(settings)
    out={"settings":len(settings),"single_query_conditional_independence_checks":comparisons,
         "any_single_improved":sum(1 for x in settings if x["best_one"]>x["baseline"]),
         "two_improved":sum(1 for x in settings if x["gain"]>0),
         "two_perfect":sum(1 for x in settings if x["ask_M1_and_M2"]==1),
         "balanced":next(x for x in settings if x["p"]==x["q"]==x["r"]==.5)}
    (DATA/"two_questions.json").write_text(json.dumps(out,indent=2)+"\n")
    print(out)


if __name__=="__main__":
    follow()

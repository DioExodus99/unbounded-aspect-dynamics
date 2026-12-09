"""Prediction and output conventions shared by the two branches."""
from collections import defaultdict
import csv
import gzip
import hashlib
import io

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


def probability(x,y,test):
    if len(set(y))<2:
        return np.full(len(test),(sum(y)+.5)/(len(y)+1))
    scale=StandardScaler().fit(x)
    fit=LogisticRegression(C=1.,solver="lbfgs",tol=1e-10,max_iter=3000)
    fit.fit(scale.transform(x),y)
    return fit.predict_proba(scale.transform(test))[:,1]


def select(rows,prefix):
    people=defaultdict(list)
    for r in rows:
        key=f"{prefix}/{r['who']}/{r['index']}"
        people[r["who"]].append((hashlib.sha256(key.encode()).digest(),r))
    groups=[sorted(people[k],key=lambda item:item[0]) for k in sorted(people)]
    chosen=[g[i][1] for i in range(max(map(len,groups))) for g in groups if i<len(g)][:500]
    assert len(chosen)==500
    return chosen


def score(rows,method):
    return float(np.mean([(r[method]-r["y"])**2 for r in rows]))


def save(path,rows):
    fields=list(dict.fromkeys(k for r in rows for k in r))
    stream=io.StringIO(newline="")
    writer=csv.DictWriter(stream,fieldnames=fields,delimiter="\t",lineterminator="\n")
    writer.writeheader()
    for r in rows:
        writer.writerow({k:format(v,".12g") if isinstance(v,float) else v for k,v in r.items()})
    raw=stream.getvalue().encode()
    path.write_bytes(gzip.compress(raw,mtime=0) if path.suffix==".gz" else raw)


def interval(rows,method,reference,group):
    buckets=defaultdict(list)
    for r in rows:
        buckets[group(r)].append((r[method]-r["y"])**2-(r[reference]-r["y"])**2)
    gs=list(buckets.values())
    sums=np.array([sum(g) for g in gs])
    sizes=np.array(list(map(len,gs)))
    rng=np.random.default_rng(18168)
    samples=rng.integers(len(gs),size=(2000,len(gs)))
    diff=sums[samples].sum(axis=1)/sizes[samples].sum(axis=1)
    lo,hi=np.quantile(diff,[.025,.975])
    return dict(method=method,reference=reference,n=len(rows),groups=len(gs),difference=sums.sum()/sizes.sum(),
                lower=lo,upper=hi)

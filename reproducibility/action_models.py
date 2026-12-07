"""Nested held-out classifiers, with scaling and interaction construction confined to training."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from perspective_stats import mean


def compare(tr,te,base,added=(),products=(),label="y",weight=None):
    columns=list(dict.fromkeys([*base,*added,*[f for pair in products for f in pair]]))
    weights=np.ones(len(tr)) if weight is None else np.asarray(weight,float)
    weights=weights/weights.mean()
    scaler=StandardScaler().fit(tr[columns],sample_weight=weights)
    def design(d,expanded):
        z=pd.DataFrame(scaler.transform(d[columns]),columns=columns,index=d.index)
        parts=[z[list(base)]]
        if expanded:
            if added:parts.append(z[list(added)])
            for a,b in products:parts.append((z[a]*z[b]).rename(a+"*"+b))
        return pd.concat(parts,axis=1).to_numpy()
    def predictions(expanded):
        m=LogisticRegression(C=1,max_iter=600,tol=1e-8)
        m.fit(design(tr,expanded),tr[label],sample_weight=weights)
        return m.predict_proba(design(te,expanded))[:,1]
    p0=predictions(False);p1=predictions(True);y=te[label].to_numpy()
    return pd.DataFrame({"base":(p0-y)**2,"extra":(p1-y)**2,"gain":(p0-y)**2-(p1-y)**2},index=te.index)


def sed(root):
    from prepare_action_sedation import prepare
    path=root/"action_sedation.csv"
    if not path.exists():prepare(root)
    d=pd.read_csv(path);assert len(d)==91
    return d


def pair(d,column,hi,lo):
    p=d.groupby(["person","state"])[column].mean().unstack().dropna(subset=[hi,lo])
    return mean(p[hi]-p[lo])


def state_cv(d,base,added=(),products=(),awake="EC"):
    d=d[d.state.isin([awake,"SED"])].copy();d["y"]=d.state.eq("SED").astype(int)
    out=[]
    for who,te in d.groupby("person"):
        tr=d[d.person!=who];w=1/tr.groupby(["person","y"]).person.transform("size")
        scores=compare(tr,te,base,added,products,weight=w)
        out.append(scores.groupby(te.y).mean().mean())
    return pd.DataFrame(out)

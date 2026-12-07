"""Common EEG features, explicit report endpoint and held-out prediction models."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from prepare_perspective_eeg import prepare


def signals(root):
    path=root/"perspective_eeg.csv"
    if not path.exists():
        prepare(root)
    d=pd.read_csv(path,dtype={"case":str})
    assert d.groupby("study").size().to_dict()=={"oudiette":246,"zhang":308}
    assert not d.duplicated(["study","case"]).any()
    d["detail"]=d.report.map({0:0,1:0,2:1})
    return d


def loss_change(train,test,extra):
    # Accessible, site-independent inputs. All fitted parameters come from training people only.
    y=train.detail.to_numpy()
    weights=1/train.groupby("person").person.transform("size").to_numpy()
    weights*=len(train)/weights.sum()
    def loss(features):
        scale=StandardScaler().fit(train[features],sample_weight=weights)
        def design(d):
            stage=np.column_stack([d.stage.eq(s) for s in (0,1,2,3,5)])
            return np.column_stack([stage,scale.transform(d[features])])
        model=LogisticRegression(C=1,max_iter=1000,tol=1e-8)
        model.fit(design(train),y,sample_weight=weights)
        pred=model.predict_proba(design(test))[:,1]
        return (pred-test.detail.to_numpy())**2
    common=["eye_late_slow","eye_late_alpha"]
    return loss(common)-loss(common+extra)

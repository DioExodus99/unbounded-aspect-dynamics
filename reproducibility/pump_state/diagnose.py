"""Exploratory return-only diagnostic defined after the primary scores were known."""
import argparse
import hashlib
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from run import workbook,release_track,checkpoints,features,write_table,brier


def analyse(tracks):
    cohorts={r:checkpoints(r,tr)["return"] for r,tr in tracks.items()}
    scores,counts=[],[]
    for tr,te in ((35,5),(5,35)):
        train=cohorts[tr]
        test=cohorts[te]
        assert all(r["selected"] for r in test)
        y=np.array([r["y"] for r in test])
        baseline=(sum(r["y"] for r in train)+.5)/(len(train)+1)
        for lo,hi in ((5,10),(4,8),(6,12)):
            limits=[lo,hi]
            def index(r):
                return int(np.searchsorted(limits,r["age"],side="left"))
            probs=[]
            for i in range(3):
                training=[r for r in train if index(r)==i]
                testing=[r for r in test if index(r)==i]
                pr=(sum(r["y"] for r in training)+.5)/(len(training)+1) if training else baseline
                probs.append(pr)
                counts.append(dict(test_run=te,lower_cut=lo,upper_cut=hi,bin=i+1,
                                   train_n=len(training),train_y=sum(r["y"] for r in training),
                                   test_n=len(testing),test_y=sum(r["y"] for r in testing),
                                   train_probability=pr))
            scores.append(dict(test_run=te,method=f"age_bands_{lo}_{hi}",n=len(test),
                               brier=brier(y,np.array([probs[index(r)] for r in test]))))
        for model in ("sphere_local","sphere_full"):
            x=features(train,tracks[tr][:,1],model)[:,1:]
            z=features(test,tracks[te][:,1],model)[:,1:]
            scaler=StandardScaler().fit(x)
            estimator=LogisticRegression(C=1.,solver="lbfgs",tol=1e-10,max_iter=3000)
            estimator.fit(scaler.transform(x),[r["y"] for r in train])
            pr=estimator.predict_proba(scaler.transform(z))[:,1]
            scores.append(dict(test_run=te,method=model+"_omit_elapsed",n=len(test),brier=brier(y,pr)))
    return scores,counts


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("rotary",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    wb=workbook(a.rotary)
    tracks={5:release_track(wb["Fig.3"],4,8),35:release_track(wb["Fig.4"],8,20)}
    wb.close()
    scores,counts=analyse(tracks)
    a.out.mkdir(exist_ok=True,parents=True)
    write_table(a.out/"return_diagnostics.tsv",scores)
    write_table(a.out/"return_age_bands.tsv",counts)
    names=("return_diagnostics.tsv","return_age_bands.tsv")
    manifest="".join(hashlib.sha256((a.out/n).read_bytes()).hexdigest()+"  "+n+"\n" for n in names)
    (a.out/"DIAGNOSTIC_SHA256SUMS").write_text(manifest)

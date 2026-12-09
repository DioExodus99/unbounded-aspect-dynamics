"""Independently score the entire forecast ledger and check held-out training and label bounds."""
import argparse
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parents[2]/"results/dream_probe"
MODELS=("frequency","stage_eye","ordinary","sphere")


def check_fold(target, regime, meta, forecast):
    # Rebuild a signed 12-second probability from individual training rows, using
    # direct vector subtraction in place of the main script's distance matrices.
    first=forecast.iloc[0]
    test=meta[(meta.study==target)&(meta.episode==first.episode)].iloc[0]
    train=meta[meta.study!=target] if regime=="transfer" else meta[(meta.study==target)&(meta.person!=test.person)]
    assert len(train) and not ((train.study==target)&(train.person==test.person)).any()
    both=pd.concat([train,test.to_frame().T],ignore_index=True)
    def block(x):
        d=((x[:-1,None,:]-x[None,:-1,:])**2).sum(axis=2)
        dist=((x[:-1]-x[-1])**2).sum(axis=1)
        return dist/np.median(d[d>0]) if np.any(d>0) else np.zeros_like(dist)
    eye=np.column_stack([(both[f"eye_early_{b}"].astype(float)+both[f"eye_late_{b}"].astype(float))/2 for b in ("slow","alpha")])
    base=block(eye)+(train.stage.to_numpy()!=test.stage)
    w=train.person.map(1/train.person.value_counts()).to_numpy()
    w*=len(w)/w.sum()
    labels=train.report.astype(int).to_numpy()
    counts=np.bincount(labels, weights=w,minlength=3)
    prior=(counts+.5)/(len(w)+1.5)
    expected={"frequency":prior}
    for model in MODELS[1:]:
        dist=base.copy()
        if model!="stage_eye":
            cols=[]
            for site in ("C3","O1"):
                windows=[]
                for when in ("early","late"):
                    a=both[[f"{site}_{when}_slow",f"{site}_{when}_alpha"]].to_numpy(float)
                    triple=np.column_stack((a,1-a.sum(axis=1)))
                    windows.append(np.sqrt(np.maximum(triple,0)) if model=="sphere" else triple)
                cols.extend([(windows[0]+windows[1])/2,windows[1]-windows[0]])
            dist+=block(np.column_stack(cols))
        weighted=w*np.exp(-dist/2)
        expected[model]=(np.bincount(labels,weights=weighted,minlength=3)+prior)/(weighted.sum()+1)
    for model in MODELS:
        np.testing.assert_allclose(expected[model],first[[f"{model}_{c}" for c in range(3)]].to_numpy(float),atol=2e-9)


def verify(out, source):
    read=lambda name:pd.read_csv(out/name,sep="\t")
    scores=read("phases.tsv").set_index("phase")
    assert list(scores.index)==list(range(14159,15159))
    dims=["target","regime","training_weight","window_seconds","view","endpoint"]
    assert len(scores[dims].drop_duplicates())==1000
    ledger=pd.concat([read(f"forecasts_{study}_{regime}.tsv.gz") for study,regime in
                      product(("turku","oudiette"),("transfer","within"))])
    assert not ledger.duplicated(["first_phase","episode"]).any()
    bounds=read("mask_reveal.tsv").set_index("phase_any")
    chart=read("dne.tsv")
    inventory=pd.read_csv(source/"inventory.tsv",sep="\t")
    features=pd.read_csv(source/"features.tsv.gz",sep="\t")
    good=inventory[inventory.all_windows_finite & inventory.report.notna()]
    assert len(inventory)==380 and len(good)==368 and good.groupby("study").person.nunique().sum()==80
    assert len(ledger)==368*2*2*5*5
    n1=inventory.query("matching == 'no_match'")
    assert len(n1)==1 and n1.study.iloc[0]=="turku" and not n1.all_windows_finite.any()
    f12 = features[features.length==12].merge(good[["study","episode"]],on=["study","episode"],validate="one_to_one")
    for first,table in ledger.groupby("first_phase"):
        config=scores.loc[first]
        cohort=good[good.study==config.target].set_index("episode").sort_index()
        tab=table.set_index("episode").sort_index()
        assert tab.index.equals(cohort.index)
        assert np.array_equal(tab.person,cohort.person) and np.array_equal(tab.report,cohort.report)
        for offset,end in enumerate(("any","content","impression_if_no_content","content_if_affirmative","three_class")):
            row=scores.loc[first+offset]
            assert row.endpoint==end and (config[dims[:-1]]==row[dims[:-1]]).all()
            take=tab.report<2 if end=="impression_if_no_content" else (tab.report>0 if end=="content_if_affirmative" else tab.report.notna())
            use=tab[take]
            assert len(use)==row.episodes and use.person.nunique()==row.people
            for model in MODELS:
                p=use[[f"{model}_{c}" for c in range(3)]].to_numpy()
                np.testing.assert_allclose(p.sum(axis=1),1,atol=2e-9)
                y=use.report.to_numpy(dtype=int)
                if end=="three_class":
                    err=(p*p).sum(axis=1)+1-2*p[np.arange(len(y)),y]
                elif end=="impression_if_no_content":
                    err=(p[:,1]/(p[:,0]+p[:,1])-(y==1))**2
                elif end=="content_if_affirmative":
                    err=(p[:,2]/(p[:,1]+p[:,2])-(y==2))**2
                else:
                    prob=1-p[:,0] if end=="any" else p[:,2]
                    truth=y>0 if end=="any" else y==2
                    err=(prob-truth)**2
                avg=pd.Series(err,index=use.index).groupby(use.person).mean().mean()
                assert abs(avg-row[model+"_brier"])<2e-9
        if first not in bounds.index:
            continue
        check_fold(config.target,config.regime,f12,table)
        bound=bounds.loc[first]
        assert bound.lower<=bound.revealed<=bound.upper
        assert abs(bound.revealed-config.sphere_minus_ordinary)<2e-9
        for r in chart[(chart.target==config.target)&(chart.regime==config.regime)].itertuples():
            v=np.array([r.sphere_x,r.sphere_y,r.sphere_z])
            np.testing.assert_allclose(v@v,1,atol=2e-9)
            np.testing.assert_allclose(v[:2]/(1-v[2]),[r.predicted_any,r.predicted_content],atol=2e-9)
        if config.target=="turku":
            # Enumerate all 2,048 assignments with full paired losses.
            y=(tab.report.to_numpy()==2).astype(int)
            missing=np.flatnonzero(y==0)
            assert len(missing)==11
            w=tab.person.map(1/tab.person.value_counts()).to_numpy()/tab.person.nunique()
            a=1-tab.sphere_0.to_numpy()
            b=1-tab.ordinary_0.to_numpy()
            vals=[]
            for assignment in product((0,1),repeat=11):
                y[missing]=assignment
                vals.append(w@((a-y)**2-(b-y)**2))
            np.testing.assert_allclose([min(vals),max(vals)],[bound.lower,bound.upper],atol=2e-9)
    questions=read("questions.tsv.gz")
    assert len(questions)==7000 and questions.phase.nunique()==1000
    assert list(questions.phase.unique())==list(scores.index)
    for _,g in questions.groupby("phase"):
        assert list(g.question.str.split().str[0])==["Who","What","Where","Why","When","How","If"]
    print("Verified 1,000 phases, four model scores each, held-out primary fold reconstruction, exact Turku masked bounds, DNE inverses and 7,000 questions.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=OUT)
    p.add_argument("--out",type=Path,default=OUT)
    args=p.parse_args()
    verify(args.out,args.source)

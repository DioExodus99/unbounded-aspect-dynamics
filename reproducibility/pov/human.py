"""Human report geometry, grouped predictive tests and class-availability audits."""
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from perspective_body import hands
from prepare_perspective_eeg import prepare
from geometry import degrees_between, off_line


def ordered_id(s):
    return sha256(("UAD POV 1455 / " + str(s)).encode()).hexdigest()


def ownership(root):
    d = hands(root).copy()
    d["order_key"] = d.Participant.map(ordered_id)
    d = d.sort_values("order_key").reset_index(drop=True)
    base = (d[["S1.Asynchronous","S3.Asychronous"]].to_numpy()+3)/6
    end = (d[["S1.Synchronous","S3.Synchronous"]].to_numpy()+3)/6
    assert np.isfinite([base,end]).all() and np.min([base,end]) >= 0 and np.max([base,end]) <= 1
    diag = off_line(base,end,-1,1)
    fixed = off_line(base,end,0,1)
    groups = d.Instruction_Condition.to_numpy()
    predictions = {}
    for model in ("unchanged","shared","touch_only","separate"):
        out = np.empty_like(end)
        for group in np.unique(groups):
            test = groups == group
            delta = (end-base)[~test].mean(axis=0)
            shift = {"unchanged":[0,0],"shared":np.repeat(delta.mean(),2),
                     "touch_only":[delta[0],0],"separate":delta}[model]
            out[test] = np.clip(base[test]+shift,0,1)
        predictions[model] = out
    rates = []
    for label, select in ([("all",np.ones(len(d),dtype=bool))]+
                          [(f"instruction_{g}",groups==g) for g in sorted(set(groups))]+
                          [(f"{g}_first",d.Firstcondition.eq(g).to_numpy()) for g in ("A","S")]):
        sub = d[select]
        rates.append(dict(group=label,n=len(sub),touch_change=sub.change1.mean(),ownership_change=sub.change3.mean(),
                          visual_change=sub.change4.mean(),visual_n=sub.change4.count(),
                          median_diagonal_deg=np.median(diag[select]),median_constant_b_deg=np.median(fixed[select]),
                          **{m+"_rmse_points":6*np.sqrt(np.mean((p[select]-end[select])**2)) for m,p in predictions.items()}))
    rows = []
    for i in range(len(d)):
        rows.append(dict(phase=1455+i,family="ownership",delta_touch=round(6*(end[i,0]-base[i,0])),
                         delta_owner=round(6*(end[i,1]-base[i,1])),separation_deg=degrees_between(base[i],end[i]),
                         diagonal_deg=diag[i],fixed_b_deg=fixed[i],
                         shared_error=6*np.sqrt(np.mean((predictions["shared"][i]-end[i])**2)),
                         touch_only_error=6*np.sqrt(np.mean((predictions["touch_only"][i]-end[i])**2))))
    return pd.DataFrame(rows),pd.DataFrame(rates)


EYE = ["eye_late_slow","eye_late_alpha"]
SCALP = ["O1_late_slow","O1_late_alpha","C3_late_slow","C3_late_alpha"]
MODELS = ("baseline","additive","joint")


def train_forecast(train, test):
    weights = 1/train.groupby("person").person.transform("size").to_numpy()
    weights *= len(train)/weights.sum()
    cols = EYE + SCALP
    scaler = StandardScaler().fit(train[cols], sample_weight=weights)
    def design(d):
        f = scaler.transform(d[cols])
        st = np.stack([d.stage.eq(k).to_numpy() for k in (0,1,2,3,5)],axis=1)
        base = np.column_stack((st,f[:,:2]))
        add = np.column_stack((st,f))
        return dict(baseline=base,additive=add,joint=np.column_stack((add,f[:,2]*f[:,4],f[:,3]*f[:,5])))
    tr, te = design(train),design(test)
    out = {}
    for m in MODELS:
        model = LogisticRegression(C=1,solver="lbfgs",max_iter=2000,tol=1e-9)
        model.fit(tr[m],train.report.astype(int),sample_weight=weights)
        probs = np.zeros((len(test),3))
        probs[:,model.classes_] = model.predict_proba(te[m])
        out[m] = np.column_stack((probs[:,1]+probs[:,2],probs[:,2]))
    return out


def metrics(test, forecasts, cohort, method, subset):
    ids = test.person.to_numpy()
    codes = test.report.to_numpy()
    use = np.isfinite(codes)
    if subset == "N2":
        use &= test.stage.to_numpy()==2
    true = np.column_stack((codes[use]>0,codes[use]==2)).astype(float)
    if not use.any():
        raise ValueError("Empty scoring subset")
    rows, person_losses = [], {}
    for model in MODELS:
        pred = forecasts[model][use]
        errors = (true-pred)**2
        x = pd.DataFrame({"person":ids[use],"any":errors[:,0],"detail":errors[:,1],
                          "sphere_deg":degrees_between(true,pred)}).groupby("person").mean()
        person_losses[model] = x[["any","detail"]].mean(axis=1).to_numpy()
        rows.append(dict(cohort=cohort,training=method,subset=subset,model=model,n=int(use.sum()),
                         people=len(x),any_brier=x["any"].mean(),detail_brier=x["detail"].mean(),
                         brier=person_losses[model].mean(),mean_sphere_deg=x.sphere_deg.mean()))
    gain = person_losses["additive"]-person_losses["joint"]
    rng = np.random.default_rng(14552454)
    ci = np.quantile(rng.choice(gain,size=(10000,len(gain)),replace=True).mean(axis=1),[.025,.975])
    return rows,dict(cohort=cohort,training=method,subset=subset,gain=gain.mean(),
                     low=ci[0],high=ci[1],improved=int((gain>0).sum()),people=len(gain))


def sleep(root):
    path=root/"perspective_eeg.csv"
    release_hash = "66dd892dd45780edaeec9bd45a9a2ecba5627811b88f1c4859889747d9e05bab"
    if not path.exists() or sha256(path.read_bytes()).hexdigest() != release_hash:
        prepare(root)  # Rebuild from hash-verified raw archives on cache or environment changes.
    d=pd.read_csv(path,dtype={"case":str})
    assert np.isfinite(d[EYE+SCALP]).all().all() and not d.duplicated(["study","case"]).any()
    records,scores,intervals,counts,all_forecasts=[],[],[],[],[]
    phase=1808
    for study,n in (("zhang",308),("oudiette",246)):
        test=d[d.study==study].copy()
        test["order_key"]=test["case"].map(ordered_id)
        test=test.sort_values("order_key").reset_index(drop=True)
        assert len(test)==n
        internal={m:np.full((n,2),np.nan) for m in MODELS}
        for person, held in test.groupby("person"):
            train=test[(test.person!=person)&test.report.notna()]
            fitted=train_forecast(train,held)
            for m in MODELS:
                internal[m][held.index]=fitted[m]
        external=train_forecast(d[(d.study!=study)&d.report.notna()],test)
        for method,forecasts in (("held_person",internal),("other_study",external)):
            for p in forecasts.values():
                assert np.isfinite(p).all() and np.all((p>=-1e-10)&(p<=1+1e-10)) and np.all(p[:,1]<=p[:,0]+1e-12)
            for m,p in forecasts.items():
                for j,(a,b) in enumerate(p):
                    all_forecasts.append(dict(phase=phase+j,cohort=study,training=method,model=m,
                                              any_probability=a,detail_probability=b))
            for subset in ("all","N2"):
                sc,ci=metrics(test,forecasts,study,method,subset)
                scores.extend(sc); intervals.append(ci)
        count=test.report.value_counts()
        counts.append(dict(cohort=study,people=test.person.nunique(),episodes=n,negative=int(count.get(0,0)),
                           without_detail=int(count.get(1,0)),detail=int(count.get(2,0)),missing=int(test.report.isna().sum())))
        for i,r in test.iterrows():
            a,b=internal["joint"][i]
            c,e=external["joint"][i]
            valid=pd.notna(r.report)
            observed=np.array([r.report>0,r.report==2],float)
            rec=dict(phase=phase,family=study,scored=int(valid),joint_any=a,joint_detail=b,forecast_gap=a-b,
                     external_any=c,external_detail=e,model_separation_deg=degrees_between([a,b],[c,e]))
            if valid:
                rec.update(baseline_loss=np.mean((observed-internal["baseline"][i])**2),
                           additive_loss=np.mean((observed-internal["additive"][i])**2),
                           joint_loss=np.mean((observed-internal["joint"][i])**2))
            else:
                rec.update(baseline_loss=None,additive_loss=None,joint_loss=None)
            records.append(rec); phase+=1
    return tuple(map(pd.DataFrame,(records,scores,intervals,counts,all_forecasts)))

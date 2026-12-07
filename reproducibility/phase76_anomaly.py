"""Test unsigned EEG atypicality and signed EEG features in new people during scored N2."""
from collections import Counter
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
from phase73_sleep_windows import command, verified, summarize

FEATURES = ["PSD_delta_norm","PSD_beta_norm","Permutation_Entropy","WSMI_theta"]
MODELS = {"rate":[], "anomaly":[4], "signed":[0,1,2,3], "both":list(range(5))}


def calibrated(root,seed):
    df = pd.read_csv(verified(root,"Marker_values.csv")).query("state == 'N2'")
    rng = np.random.default_rng(seed)
    groups = []
    for person, part in df.groupby("subject",sort=True):
        if len(part) < 20:
            continue
        order = rng.permutation(len(part))
        cal,ev = np.split(order,[len(part)//2])
        values = part[FEATURES].to_numpy()
        middle = np.median(values[cal],axis=0)
        scale = 1.4826*np.median(np.abs(values[cal]-middle),axis=0)
        if not np.isfinite(values).all() or (scale<=0).any():
            raise ValueError("Undefined baseline")
        signed = np.clip((values[ev]-middle)/scale,-5,5)
        atypicality = np.log1p(np.sqrt((signed**2).mean(axis=1)))
        rows = pd.DataFrame(np.column_stack((signed,atypicality)),columns=range(5))
        rows["person"],rows["cohort"] = person,part.Group.iloc[0]
        rows["y"] = part.response.iloc[ev].eq("responsive").astype(int).to_numpy()
        groups.append(rows)
    return pd.concat(groups,ignore_index=True)


def weights(frame):
    counts = Counter(frame.person)
    return np.array([1/counts[x] for x in frame.person])


def forecast(train,test,columns):
    w = weights(train)
    if not columns:
        return np.full(len(test),np.average(train.y,weights=w))
    scaler=StandardScaler().fit(train[columns],sample_weight=w)
    model=LogisticRegression(C=1,max_iter=500,tol=1e-8)
    model.fit(scaler.transform(train[columns]),train.y,sample_weight=w)
    return model.predict_proba(scaler.transform(test[columns]))[:,1]


def metrics(data,predictions):
    errors = {}
    aucs = {}
    mixed=[d for _,d in data.groupby("person") if d.y.nunique()==2]
    for model,prob in predictions.items():
        errors[model]=(data.y-prob).pow(2).groupby(data.person).mean()
        aucs[model]=float(np.mean([roc_auc_score(p.y,prob.loc[p.index]) for p in mixed])) if mixed else None
    return {"people":data.person.nunique(),"trials":len(data),"responsive":int(data.y.sum()),
            "mixed_people":len(mixed),"brier":{k:float(s.mean()) for k,s in errors.items()},
            "within_person_auc":aucs,
            "anomaly_gain_given_signed":summarize(errors["signed"]-errors["both"]),
            "signed_gain_given_anomaly":summarize(errors["anomaly"]-errors["both"])}


def heldout(data):
    predictions={k:pd.Series(index=data.index,dtype=float) for k in MODELS}
    for person,test in data.groupby("person"):
        train=data[data.person.ne(person)]
        for k,cols in MODELS.items():
            predictions[k].loc[test.index]=forecast(train,test,cols)
    return metrics(data,predictions)


def compute(root):
    runs = {}
    for seed in (7601,7602,7603):
        d = calibrated(root,seed)
        runs[str(seed)] = {name:heldout(group) for name,group in d.groupby("cohort")}
    return runs


if __name__ == "__main__":
    command(compute)

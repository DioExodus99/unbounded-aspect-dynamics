"""Compare observed recognition thresholds with independently recorded saltiness ratings."""
import argparse
import hashlib
import io
import json
import re
import sys
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
from scipy.stats import spearmanr, t

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"experience_bridge"))
from data import SHA, obtain


def read_workbook(raw):
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("Unexpected source workbook")
    book = openpyxl.load_workbook(io.BytesIO(raw),read_only=True,data_only=True)
    sheet = list(book["3.2 Recognition Threshold"].values)
    cols = [i for i,label in enumerate(sheet[2]) if label == "RT(g/L)"]
    assert cols == [13,28,43,58,73]
    thresholds = {int(r[0][1:]):[r[i] for i in cols] for r in sheet
                  if isinstance(r[0],str) and re.fullmatch(r"A\d+",r[0])}
    assert sorted(thresholds) == list(range(1,69))
    threshold = pd.DataFrame.from_dict(thresholds,orient="index").sort_index().to_numpy(float)
    assert np.isfinite(threshold).all() and (threshold > 0).all()
    rating = pd.read_csv(ROOT/"results/experience_bridge/taste.tsv.gz",sep="\t")
    wide = rating.pivot(index="person",columns=["block","level"],values="log_rating").sort_index(axis=1).sort_index()
    assert list(wide.index) == sorted(thresholds)
    cubes = wide.to_numpy().reshape(68,8,8)
    # Independently check the older extract against the separate native rating sheet.
    raw_ratings = np.empty_like(cubes)
    observed = set()
    for r in book["3.4 gLMS"].values:
        if isinstance(r[0],str) and re.fullmatch(r"A\d+",r[0]):
            expected = [[v if isinstance(v,(int,float)) else np.nan for v in r[1+10*i:9+10*i]] for i in range(8)]
            person = int(r[0][1:])
            assert person not in observed
            observed.add(person)
            np.testing.assert_allclose(cubes[person-1],expected,rtol=0,atol=1e-12,equal_nan=True)
            raw_ratings[person-1] = expected
    assert observed == set(thresholds)
    book.close()
    return threshold,raw_ratings


def mean_interval(values):
    v = np.asarray(values)
    v = v[np.isfinite(v)]
    mean = np.mean(v)
    radius = t.ppf(.975,len(v)-1)*v.std(ddof=1)/np.sqrt(len(v))
    return [float(mean),float(mean-radius),float(mean+radius)]


def ordering(mat, gap):
    delta = mat[:, gap:] - mat[:, :-gap]
    valid = np.isfinite(delta)
    n = valid.sum(axis=1)
    correct = (delta > 0).sum(axis=1)
    return {"pairs":int(n.sum()),"correct":int(correct.sum()),"ties":int((delta == 0).sum()),
            "reversals":int((delta < 0).sum()),"person_mean_correct":float(np.mean(correct/n))}


def forecast(frame, omit=None):
    f = frame[frame.person != omit] if omit is not None else frame
    folds = (f.person.to_numpy()-1)%4
    result = np.zeros((len(f),2))
    ids = f.carrier.to_numpy()
    base = np.column_stack([np.eye(4)[ids],f.water_low,f.water_log_threshold])
    for k in range(4):
        train = folds != k
        for j,x in enumerate((base,np.column_stack([base,f["shift"]]))):
            beta = np.linalg.lstsq(x[train],f.low_delta.to_numpy()[train],rcond=None)[0]
            result[~train,j] = (f.low_delta.to_numpy()[~train]-x[~train]@beta)**2
    by_person = pd.DataFrame(result,index=f.person).groupby(level=0).mean()
    gain = by_person.iloc[:,0]-by_person.iloc[:,1]
    return {"people":len(by_person),"rows":len(f),"baseline_rmse":float(np.sqrt(by_person.iloc[:,0].mean())),
            "augmented_rmse":float(np.sqrt(by_person.iloc[:,1].mean())),"gain":float(gain.mean()),
            "fold_gain":[float(gain[(gain.index-1)%4 == k].mean()) for k in range(4)]}


def run(raw,out):
    th,cubes = read_workbook(raw)
    source = []
    rows = {}
    for j in range(4):
        water, pungent = cubes[:,2*j], cubes[:,2*j+1]
        shift = np.log2(th[:,0]/th[:,j+1])
        change = pungent-water
        low = np.mean(change[:,:4],axis=1)
        high = np.mean(change[:,4:],axis=1)
        valid = np.isfinite(low)
        complete = valid & np.isfinite(high)
        threshold_stats = mean_interval(shift)
        # Preserve ties when equivalent log contrasts differ only by floating-point evaluation.
        rho = spearmanr(np.round(shift[valid],12),np.round(low[valid],12)).statistic
        rows[f"P{j+1}"] = {
            "water_over_carrier_ratio_mean_and_ci":np.exp2(threshold_stats).tolist(),
            "lower_tied_higher_thresholds":[int((shift>0).sum()),int((shift==0).sum()),int((shift<0).sum())],
            "threshold_vs_low_rating_rho":float(rho),"correlation_n":int(valid.sum()),
            "dose_interaction_n":int(complete.sum()),
            "mean_low_rating_change":float(np.mean(low[complete])),
            "mean_high_rating_change":float(np.mean(high[complete])),
            "low_minus_high_change_and_ci":mean_interval((low-high)[complete]),
            "adjacent":ordering(water,1),"four_apart":ordering(water,4)}
        source.extend([{"person":i+1,"carrier":j,"low_delta":low[i],"shift":shift[i],
                        "water_low":float(np.mean(water[i,:4])),"water_log_threshold":np.log2(th[i,0])}
                       for i in np.flatnonzero(valid)])
    frame = pd.DataFrame(source)
    pred = forecast(frame)
    omitted = np.array([forecast(frame,i)["gain"] for i in sorted(frame.person.unique())])
    n = len(omitted)
    rad = t.ppf(.975,n-1)*np.sqrt((n-1)/n*((omitted-omitted.mean())**2).sum())
    pred["jackknife_gain_ci"] = [pred["gain"]-rad,pred["gain"]+rad]
    (out/"sensory.json").write_text(json.dumps({"carriers":rows,"forecast":pred},indent=2,allow_nan=False)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--workbook",type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    run(args.workbook.read_bytes() if args.workbook else obtain(),args.output)

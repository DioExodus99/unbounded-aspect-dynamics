"""Five-nanosecond contact-state forecasts in two held-out rotary-pump runs."""
import argparse
import csv
import gzip
import hashlib
import io
from pathlib import Path
import sys

import numpy as np
from openpyxl import load_workbook
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"reproducibility"/"ion_forecast"))
from forecast import workbook, release_track, decode_sphere

MODELS = ("frequency","ordinary_local","ordinary_full","sphere_local","sphere_full")
KR2_DIGEST = "d0d8ed187476355e08e61e6189f7d05652b054ea736f5f82748527fe0fe89a24"


def write_table(path,rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({k:format(v,".12g") if isinstance(v,float) else v for k,v in row.items()})
    raw = stream.getvalue().encode()
    path.write_bytes(gzip.compress(raw,mtime=0) if path.suffix==".gz" else raw)


def spell_inventory(run,track):
    p = track[:,3]
    zero = np.flatnonzero(p==0)
    result = []
    for span in np.split(zero,np.flatnonzero(np.diff(zero)!=1)+1):
        if len(span)<3:
            continue
        first,last = map(int,span[[0,-1]])
        back = last+1 if last+1<len(p) else None
        row = dict(run=run,loss_ns=first,zero_samples=len(span),loss_angle_deg=track[first,1],
                   change_last_3ns_before_loss_deg=track[first-1,1]-track[first-4,1],
                   return_ns=back,return_angle_deg=track[back,1] if back is not None else None,
                   change_last_3ns_before_return_deg=track[back-1,1]-track[back-4,1] if back is not None else None,
                   status="returned" if back is not None else "ended_without_observed_return")
        result.append(row)
    return result


def checkpoints(run,track):
    p = track[:,3]
    retained = {}
    ages = np.zeros(len(p),dtype=int)
    for t in range(len(ages)):
        ages[t] = ages[t-1]+1 if t and (p[t]>0)==(p[t-1]>0) else 1
    for kind in ("loss","return"):
        cases = []
        for t in range(5,len(track)-5):
            if kind=="loss":
                if p[t]==0:
                    continue
                event = next((s for s in range(t+1,t+4) if np.all(p[s:s+3]==0)),None)
            else:
                if np.any(p[t-2:t+1]>0):
                    continue
                event = next((s for s in range(t+1,t+6) if p[s]>0),None)
            w = track[t,2]
            q = (w+.5)/(w+p[t]+1)
            cases.append(dict(run=run,t=t,kind=kind,water=int(w),protein=int(p[t]),age=int(ages[t]),
                              q=q,alpha=np.arcsin(np.sqrt(q)),event=event,y=int(event is not None)))
        if kind=="return":
            chosen = {r["t"] for r in cases}
        else:
            def rank(r):
                return hashlib.sha256(f"pump-state-v1/{run}/{r['t']}".encode()).digest()
            chosen = {r["t"] for r in sorted(cases,key=rank)[:{5:285,35:580}[run]]}
        for r in cases:
            r["selected"] = r["t"] in chosen
        retained[kind] = cases
    return retained


def features(rows,angle,model):
    t = np.array([r["t"] for r in rows])
    motion = angle[t]-angle[t-3]
    spherical = model.startswith("sphere")
    local = np.array([r["alpha" if spherical else "q"] for r in rows])
    if model=="sphere_full":
        decoded = decode_sphere(np.column_stack([local,motion/36]))
        local,motion = decoded[:,0],decoded[:,1]*36
    columns = [t,np.log1p([min(r["age"],50) for r in rows]),[r["protein"] for r in rows],local]
    if model.endswith("full"):
        columns.extend([angle[t],motion])
    return np.column_stack(columns)


def predict(train,test,train_angle,test_angle,model):
    y = np.array([r["y"] for r in train])
    if model=="frequency" or len(set(y))==1:
        return np.full(len(test),(y.sum()+.5)/(len(y)+1))
    x = features(train,train_angle,model)
    scaler = StandardScaler().fit(x)
    estimator = LogisticRegression(C=1.,solver="lbfgs",tol=1e-10,max_iter=3000)
    estimator.fit(scaler.transform(x),y)
    return estimator.predict_proba(scaler.transform(features(test,test_angle,model)))[:,1]


def brier(y,p):
    return float(np.mean((np.array(y)-p)**2))


def analyse(tracks):
    parts = {run:checkpoints(run,data) for run,data in tracks.items()}
    rows,scores,shifts = [],[],[]
    for tr,te in ((35,5),(5,35)):
        for kind in ("loss","return"):
            train = parts[tr][kind]
            test = [r for r in parts[te][kind] if r["selected"]]
            y = np.array([r["y"] for r in test])
            angles = {run:tracks[run][:,1] for run in tracks}
            probs = {m:predict(train,test,angles[tr],angles[te],m) for m in MODELS}
            score = {m:brier(y,probs[m]) for m in MODELS}
            offsets = []
            for index,frac in enumerate(np.linspace(.1,.9,99),1):
                train_lag,test_lag = (int(np.rint(frac*len(angles[r]))) for r in (tr,te))
                p = predict(train,test,np.roll(angles[tr],train_lag),np.roll(angles[te],test_lag),"sphere_full")
                shifted = brier(y,p)
                offsets.append(shifted)
                shifts.append(dict(test_run=te,endpoint=kind,shift_index=index,train_lag=train_lag,
                                   test_lag=test_lag,shifted_brier=shifted,aligned_brier=score["sphere_full"]))
            scores.append(dict(test_run=te,endpoint=kind,train_cases=len(train),n=len(test),
                               positive=int(y.sum()),distinct_future_events=len({r["event"] for r in test if r["y"]}),
                               **score,ordinary_change=score["ordinary_full"]-score["ordinary_local"],
                               sphere_change=score["sphere_full"]-score["sphere_local"],
                               shifts_as_good_or_better=sum(v<=score["sphere_full"] for v in offsets),
                               median_shifted_score=np.median(offsets)))
            for i,r in enumerate(test):
                t = r["t"]
                motion = angles[te][t]-angles[te][t-3]
                a,b = r["alpha"],motion/36
                norm = 1+a*a+b*b
                rows.append(dict(phase=0,run=te,time_ns=t,endpoint=kind,state_age_samples=r["age"],
                                 water=r["water"],protein=r["protein"],q=r["q"],alpha_rad=a,
                                 angle_deg=angles[te][t],delta_3ns_deg=motion,dne_x=2*a/norm,
                                 dne_y=2*b/norm,dne_z=1-2/norm,first_future_event_ns=r["event"],
                                 y=r["y"],**{m:probs[m][i] for m in MODELS}))
    rows.sort(key=lambda r:(r["run"],r["time_ns"]))
    assert len(rows)==len({(r["run"],r["time_ns"]) for r in rows})==1000
    for i,r in enumerate(rows,17168):
        r["phase"]=i
    return rows,scores,shifts


def currents(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=KR2_DIGEST:
        raise ValueError("Unexpected Figshare source version")
    book = load_workbook(path,read_only=True,data_only=True)
    sheet = list(book["Figure1"].values)
    assert sheet[3][:4]==("time","current","time","current") and sheet[4][:4]==("ms","pA","ms","pA")
    summary,power = [],[]
    for label,c,d in ((0,0,4),(110,2,9)):
        arr=np.array([(float(r[c]),float(r[c+1])) for r in sheet[5:] if r[c] is not None])
        assert len(arr)==3578 and np.all(np.diff(arr[:,0])>0)
        base = None
        for window,low,high,stat in (("before",20,60,"mean"),("light",120,240,"mean"),
                                      ("after",320,350,"mean"),("onset_window",65,115,"maximum")):
            selected=arr[(arr[:,0]>=low)&(arr[:,0]<high),1]
            value=float(selected.mean() if stat=="mean" else selected.max())
            if window=="before":
                base=value
            summary.append(dict(intracellular_Na_mM=label,window=window,start_ms=low,end_exclusive_ms=high,
                                n_samples=len(selected),statistic=stat,current_pA=value,minus_before_pA=value-base))
        dose=sorted((float(r[d]),float(r[d+1]),float(r[d+3])) for r in sheet[5:] if r[d] is not None)
        for level,(intensity,peak,steady) in (("lowest",dose[0]),("highest",dose[-1])):
            power.append(dict(intracellular_Na_mM=label,level=level,intensity_mW_mm2=intensity,
                              normalized_peak=peak,normalized_sustained=steady))
    book.close()
    return summary,power


def questions(rows):
    out = []
    for r in rows:
        event = f"First qualifying event at {r['first_future_event_ns']} ns." if r["y"] else "No qualifying event during the five-nanosecond window."
        win = abs(r["sphere_full"]-r["y"])<abs(r["sphere_local"]-r["y"])
        qa = [
            ("Who","Which ion supplies the test observation?",f"Tracked release sodium in run {r['run']}."),
            ("What","What future change was forecast?",f"Protein-contact {r['endpoint']}. {event}"),
            ("Where","Where is the ion measured?",f"At its local oxygen neighborhood: {r['water']} water and {r['protein']} protein contacts."),
            ("Why","Why is this checkpoint eligible?",f"The present contact state has lasted {r['state_age_samples']} sampled frames."),
            ("When","When was the forecast issued?",f"At {r['time_ns']} ns, before labels through {r['time_ns']+5} ns."),
            ("How","How did UAD describe the neighborhood?",f"The water fraction {r['q']:.4f} gave a sphere angle of {r['alpha_rad']:.4f} radians."),
            ("If","If rotor timing is hidden, how does the sphere forecast change?",f"Full {r['sphere_full']:.4f}, local {r['sphere_local']:.4f}."),
            ("Can","Can the aligned rotor reading improve this case’s spherical probability error?",f"{'Yes' if win else 'No'} on this case, with observed label {r['y']}.")]
        out.extend(dict(phase=r["phase"],perspective=w,question=q,answer=a) for w,q,a in qa)
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rotary",type=Path)
    parser.add_argument("kr2",type=Path)
    parser.add_argument("out",type=Path)
    args=parser.parse_args()
    wb=workbook(args.rotary)
    tracks={5:release_track(wb["Fig.3"],4,8),35:release_track(wb["Fig.4"],8,20)}
    wb.close()
    rows,scores,shifts=analyse(tracks)
    measured,power=currents(args.kr2)
    events=[row for run,track in tracks.items() for row in spell_inventory(run,track)]
    args.out.mkdir(exist_ok=True,parents=True)
    tables={"phases.tsv":rows,"scores.tsv":scores,"timing_shifts.tsv":shifts,
            "interruptions.tsv":events,"current_windows.tsv":measured,"current_intensity.tsv":power,
            "questions.tsv.gz":questions(rows)}
    for name,table in tables.items():
        write_table(args.out/name,table)
    manifest="".join(hashlib.sha256((args.out/n).read_bytes()).hexdigest()+"  "+n+"\n" for n in sorted(tables))
    (args.out/"SHA256SUMS").write_text(manifest)


if __name__=="__main__":
    main()

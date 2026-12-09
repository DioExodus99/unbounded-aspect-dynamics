"""Forecast recorded contact lifetimes and test the consequences of sparse observation."""
import argparse
import csv
from pathlib import Path

import numpy as np
from inputs import read

Q_GRID = np.linspace(0,1,10001)
METHODS = ("ordinary","sphere","empirical")
CONFIG = [(17159,3.48,1),(17160,3.48,2),(17161,3.2,1),
          (17162,3.2,2),(17163,4.,1),(17164,4.,2)]


def episodes(mask, ids, phase, dt, grace, *, labels=False):
    """Use 10 ps entry anchors. Inspect forward from each anchor at dt spacing."""
    native_ps = 1 if labels else 10
    anchor_stride = 10//native_ps
    stride = dt//native_ps
    horizon = 100//dt
    training = mask[:1190//native_ps+1].any(axis=0)
    all_rows = []
    for partition,first,last in (("train",0,1190),("test",1210,2000)):
        for t in range(first+10*grace,last-100-(grace-1)*dt+1,10):
            i = t//native_ps
            previous = mask[i-grace*anchor_stride:i:anchor_stride].any(axis=0)
            for na,cl in np.argwhere(mask[i] & ~previous):
                future = mask[i+stride:i+(horizon+grace)*stride:stride,na,cl]
                outside = ~future[:horizon]
                if grace==2:
                    outside = outside & ~future[1:horizon+1]
                exits = np.flatnonzero(outside)
                first_exit = (int(exits[0])+1)*dt if exits.size else None
                all_rows.append(dict(phase=phase,partition=partition,time_ps=t,
                                     source_step=(4000000 if labels else 0)+t*1000,
                                     sodium=int(ids[0][na]),chloride=int(ids[1][cl]),
                                     novel_training_pair=int(not training[na,cl]),
                                     first_exit_ps=first_exit,capped_ps=first_exit or 100))
    return all_rows


def observed(rows,times):
    breaks = np.array([r["first_exit_ps"] or np.inf for r in rows])
    return breaks[:,None]>times


def fit(train_curve,dt):
    k = np.arange(1,len(train_curve)+1)
    candidates = Q_GRID[:,None]**k
    angles = np.arcsin(np.sqrt(candidates))
    curves = {}
    for method in METHODS:
        q = None
        if method=="empirical":
            curve = train_curve
        else:
            errors = candidates-train_curve if method=="ordinary" else angles-np.arcsin(np.sqrt(train_curve))
            best = np.argmin((errors**2).sum(axis=1))
            q = float(Q_GRID[best])
            curve = candidates[best]
        mean = float(dt*(1+curve[:-1].sum()))
        a,b = mean/100,float(curve[-1])
        norm = 1+a*a+b*b
        xyz = (2*a/norm,2*b/norm,1-2/norm)
        assert np.isclose(sum(j*j for j in xyz),1)
        assert np.allclose([a,b],np.array(xyz[:2])/(1-xyz[2]))
        curves[method] = (q,curve,mean,xyz)
    return curves


def evaluate(phase,rows,dt):
    times = np.arange(dt,101,dt)
    train = [r for r in rows if r["partition"]=="train"]
    test = [r for r in rows if r["partition"]=="test"]
    assert train and test
    train_curve = observed(train,times).mean(axis=0)
    curves = fit(train_curve,dt)
    scores, horizons = [], []
    groups = {"all":test,"novel_pair":[r for r in test if r["novel_training_pair"]]}
    for block in range(4):
        lower = 1210+200*block
        groups[f"block_{block+1}"] = [r for r in test if lower<=r["time_ps"]<lower+200]
    for name,subset in groups.items():
        obs = observed(subset,times)
        for method,(q,curve,mean,xyz) in curves.items():
            row = dict(phase=phase,subset=name,method=method,training_entries=len(train),test_entries=len(subset),
                       q=q,forecast_mean_ps=mean,survive_100ps=curve[-1],
                       dne_x=xyz[0],dne_y=xyz[1],dne_z=xyz[2],
                       observed_mean_ps=None,abs_mean_error_ps=None,brier=None)
            if subset:
                truth = np.mean([r["capped_ps"] for r in subset])
                assert np.isclose(truth,dt*(1+obs.mean(axis=0)[:-1].sum()))
                row.update(observed_mean_ps=truth,abs_mean_error_ps=abs(truth-mean),brier=((obs-curve)**2).mean())
            scores.append(row)
    test_counts = observed(test,times).sum(axis=0)
    train_counts = observed(train,times).sum(axis=0)
    for j,t in enumerate(times):
        horizons.append(dict(phase=phase,time_ps=t,train_at_entry=len(train),train_surviving=train_counts[j],
                             test_at_entry=len(test),test_surviving=test_counts[j],
                             **{method:curves[method][1][j] for method in METHODS}))
    return scores,horizons


def paired(rows):
    def key(r):
        return (r["partition"],r["time_ps"],r["sodium"],r["chloride"])
    dense = {key(r):r for r in rows if r["phase"]==17165}
    coarse = {key(r):r for r in rows if r["phase"]==17166}
    assert dense.keys()==coarse.keys()
    output = []
    for part in ("train","test"):
        pairs = [(a,coarse[k]) for k,a in dense.items() if k[0]==part]
        fine,rough = (np.array([r[i]["capped_ps"] for r in pairs]) for i in (0,1))
        assert np.all(fine<=rough)
        missed = sum(a["first_exit_ps"] is not None and a["first_exit_ps"]<=10 and
                     (b["first_exit_ps"] is None or b["first_exit_ps"]>10) for a,b in pairs)
        output.append(dict(partition=part,entries=len(pairs),native_mean_ps=fine.mean(),
                           coarse_mean_ps=rough.mean(),mean_extra_ps=(rough-fine).mean(),
                           median_extra_ps=np.median(rough-fine),missed_by_first_10ps=missed,
                           delayed_beyond_rounding=int(np.sum(rough>10*np.ceil(fine/10))),
                           test_horizon_ps=100))
    return output


def save(path,rows):
    fields = list(rows[0])
    with path.open("w",newline="") as stream:
        writer = csv.DictWriter(stream,fields,delimiter="\t",lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:(format(v,".12g") if isinstance(v,float) else v) for k,v in row.items()})


def perspectives(designs,scores):
    rows = []
    for phase,rule in designs.items():
        s = {r["method"]:r for r in scores if r["phase"]==phase and r["subset"]=="all"}
        ref = s["sphere"]
        qa = [
            ("Who","Who is tracked?","Identified Na and Cl ions in the public aqueous simulation."),
            ("What","What ends this clock?",rule),
            ("Where","Where are the observations?", "The public aggregate labels." if phase>=17165 else "The periodic coordinate trajectory."),
            ("Why","Why restrict the duration to 100 ps?","Every eligible entry has the same complete observation window."),
            ("When","When is scoring done?","Only entry anchors in the later segment, with 100 ps remaining."),
            ("How","How many observations train and score the forecast?",f"{ref['training_entries']} training and {ref['test_entries']} test entries."),
            ("If","If raw training survival predicts the later mean, what is its error?",f"{s['empirical']['abs_mean_error_ps']:.4f} ps."),
            ("Can","Can the sphere reduce absolute mean error relative to ordinary fitting in this phase?",
             f"{'Yes' if ref['abs_mean_error_ps']<s['ordinary']['abs_mean_error_ps'] else 'No'}. Sphere {ref['abs_mean_error_ps']:.4f} ps, ordinary {s['ordinary']['abs_mean_error_ps']:.4f} ps.")]
        rows.extend(dict(phase=phase,perspective=w,question=q,answer=a) for w,q,a in qa)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True,parents=True)
    distances,clusters,ids,audit = read(args.source)
    rows,scores,horizons,designs = [],[],[],{}
    for phase,cutoff,grace in CONFIG:
        batch = episodes(distances<=cutoff,ids,phase,10,grace)
        s,h = evaluate(phase,batch,10)
        rows.extend(batch)
        scores.extend(s)
        horizons.extend(h)
        designs[phase] = f"Distance exceeds {cutoff:g} Å for {grace} consecutive saved frame(s), dated to the first outside frame."
    for phase,dt in ((17165,1),(17166,10)):
        batch = episodes(clusters,ids,phase,dt,1,labels=True)
        s,h = evaluate(phase,batch,dt)
        rows.extend(batch)
        scores.extend(s)
        horizons.extend(h)
        designs[phase] = f"The pair first has different recorded cluster IDs on the {dt} ps clock."
    outputs = {"episodes":rows,"scores":scores,"survival":horizons,"coordinate_audit":[audit],
               "matched_clocks":paired(rows),"questions":perspectives(designs,scores)}
    for name,records in outputs.items():
        save(args.output/(name+".tsv"),records)


if __name__=="__main__":
    main()

"""Run-level outcome, exposure-conditioned angle and single-ion timing comparisons."""

import numpy as np

from shared import brier, decode_sphere, fit, release_track, width


KINDS = ("binding", "dissociation")
EDGES = (10,20,30,40)


def inventory(wb):
    events = {kind: {} for kind in KINDS}
    for row in list(wb["Fig.5"].values)[2:]:
        run, label, degree = row[1:4]
        kind = {"Event II":"binding", "Event V":"dissociation"}[label]
        events[kind][int(run)] = float(degree)
    sheet = list(wb["Sup_Fig.2"].values)[2:]
    paths = {}
    for run in range(1,51):
        seq = [(int(r[6]), float(r[6+run])) for r in sheet if r[6+run] is not None]
        if [v[0] for v in seq] != list(range(1,len(seq)+1)):
            raise ValueError(f"Broken time axis in run {run}")
        paths[run] = np.array([v[1] for v in seq])
    assert [len(events[k]) for k in KINDS] == [6,7] and sum(map(len,paths.values())) == 22700
    return paths, events


def prefix_features(path, end):
    angles = path[:end]
    theta = np.deg2rad(angles[[0,(end-1)//2,-1]])
    units = np.stack([np.cos(theta),np.sin(theta)],axis=1)
    arc = 2*np.arcsin(min(1., np.linalg.norm(units[0]-units[2])/2))
    return [angles[-1]-angles[0], np.ptp(angles)], [arc, width(*units)]


def early_comparisons(paths, events):
    rows, scores = [], []
    ids = np.array(sorted(paths))
    for end in range(5,51,5):
        direct, pairs = (np.asarray(part) for part in zip(*(prefix_features(paths[r],end) for r in ids)))
        decoded = decode_sphere(pairs)
        for kind in KINDS:
            y = np.array([int(r in events[kind]) for r in ids])
            probs = {m:np.zeros(len(ids)) for m in ("prevalence","standard","dne")}
            for fold in range(5):
                test = ids % 5 == fold
                train = ~test
                probs["prevalence"][test] = (y[train].sum()+0.5)/(train.sum()+1)
                probs["standard"][test] = fit(direct[train],y[train],direct[test])
                probs["dne"][test] = fit(decoded[train],y[train],decoded[test])
                if not np.allclose(probs["dne"][test],fit(pairs[train],y[train],pairs[test]),rtol=0,atol=1e-8):
                    raise ArithmeticError("Decode changed the forecast")
            for i,run in enumerate(ids):
                rows.append(dict(phase=10059+len(rows),run=int(run),outcome=kind,prefix_ns=end,
                                 followup_ns=len(paths[run]),fold=int(run%5),observed=int(y[i]),
                                 change_deg=direct[i,0],range_deg=direct[i,1],
                                 arc_rad=pairs[i,0],width=pairs[i,1],**{k:v[i] for k,v in probs.items()}))
            for scope, subset in (("all",np.ones(50,bool)),("500ns",np.array([len(paths[r])==500 for r in ids]))):
                scores.append(dict(prefix_ns=end,outcome=kind,scope=scope,n=int(subset.sum()),
                                   events=int(y[subset].sum()),**{k:brier(y[subset],v[subset]) for k,v in probs.items()}))
    return rows,scores


def angle_comparisons(paths, events):
    rows, scores = [], []
    exposures = {r: np.bincount(np.digitize(vals,EDGES),minlength=5) for r,vals in paths.items()}
    names = ("occupancy","density","arithmetic_mid","sphere_mid")
    for run in paths:
        training = [r for r in paths if r%5!=run%5]
        frames = sum(exposures[r] for r in training)
        for kind in KINDS:
            counts = np.bincount([np.digitize(events[kind][r],EDGES) for r in training if r in events[kind]],
                                 minlength=5)
            q = exposures[run]+0.5
            q = q/q.sum()
            p = q*(counts+0.5)/(frames+1)
            p /= p.sum()
            s = (np.sqrt(p)+np.sqrt(q))**2
            s /= s.sum()
            preds = dict(zip(names,(q,p,(p+q)/2,s)))
            marked = run in events[kind]
            label = np.digitize(events[kind][run],EDGES) if marked else None
            for i in range(5):
                rows.append(dict(phase=11059+len(rows),run=run,outcome=kind,bin=i,
                                 exposure_frames=exposures[run][i],training_frames=frames[i],
                                 training_events=counts[i],run_has_event=int(marked),
                                 observed_bin=int(i==label) if marked else "",**{m:v[i] for m,v in preds.items()}))
            if marked:
                target = np.eye(5)[label]
                for m,v in preds.items():
                    scores.append(dict(run=run,outcome=kind,model=m,
                                       multiclass_brier=float(np.sum((v-target)**2)),
                                       sphere_error_rad=float(np.arccos(np.sqrt(v[label])))))
    return rows,scores


def checkpoint_data(track, role, event):
    t = 4 + np.arange(125)*(len(track)-1-50-4)//124
    assert len(np.unique(t))==125
    p,w = track[:,3],track[:,2]
    count = np.column_stack((p,w))
    target = p if role=="incoming" else w
    q = (target[t]+0.5)/(p[t]+w[t]+1)
    angle = np.arcsin(np.sqrt(q))
    span = width(count[t-4],count[t-2],count[t])
    pair = np.column_stack((angle,span))
    features = {"elapsed":t[:,None], "fraction":q[:,None], "sphere":angle[:,None],
                "dne":decode_sphere(pair)}
    positive = ((t<event) & (event<=t+50)).astype(int)
    return t, t<event, positive, pair, features


def checkpoints(wb):
    specs = {("incoming",5):("Fig.2",4,8,183), ("incoming",35):("Fig.4",4,12,550),
             ("outgoing",5):("Fig.3",4,8,330), ("outgoing",35):("Fig.4",8,20,750)}
    samples={}
    for key,(sheet,contact,energy,event) in specs.items():
        samples[key]=checkpoint_data(release_track(wb[sheet],contact,energy),key[0],event)
    rows, scores = [], []
    for role, run in specs:
        partner = 35 if run==5 else 5
        _,in_train,train_y,_,train = samples[role,partner]
        times,risk,y,pairs,test = samples[role,run]
        probabilities = {"prevalence":np.full(risk.sum(),(train_y[in_train].sum()+0.5)/(in_train.sum()+1))}
        probabilities.update({m:fit(x[in_train],train_y[in_train],test[m][risk]) for m,x in train.items()})
        i = 0
        for j,t in enumerate(times):
            active = risk[j]
            rows.append(dict(phase=11559+len(rows),run=run,ion=role,time_ns=int(t),train_run=partner,
                             endpoint_ns=specs[role,run][-1],at_risk=int(active),
                             event_within_50ns=int(y[j]) if active else "",angle_rad=pairs[j,0],width=pairs[j,1],
                             **{m:v[i] if active else "" for m,v in probabilities.items()},
                             status="at_risk" if active else "event_already_recorded"))
            if active: i+=1
        scores.append(dict(run=run,ion=role,at_risk=int(risk.sum()),positive=int(y.sum()),
                           **{m:brier(y[risk],v) for m,v in probabilities.items()}))
    return rows,scores

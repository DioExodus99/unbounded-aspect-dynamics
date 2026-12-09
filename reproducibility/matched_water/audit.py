"""Independent checks of sampled coordinate extraction and all published numerical comparisons."""
from collections import Counter, defaultdict
from itertools import groupby
import math
import numpy as np
from design import EVENTS, FEATURES, HORIZONS, OUT, ROOT, SEEDS, manifest, read
from extract_cases import trajectory


def direct_row(xyz,ids,frame,ion,region):
    """Read frame-by-frame using scalar water sets and direct distances."""
    diff = lambda a,b:(a-b+1)%2-1
    unit = lambda a:a/np.linalg.norm(a)
    cs = diff(xyz[frame,ids["Cl"]],xyz[frame,ion])
    nearest = min(cs,key=np.linalg.norm)
    distance = np.linalg.norm(nearest)
    if distance<=.348:
        return []
    axis = unit(nearest)
    def membership(at):
        vecs = diff(xyz[at,ids["O"]],xyz[at,ion])
        lengths = np.linalg.norm(vecs,axis=1)
        mask = lengths<=.32
        if region=="cone":
            mask &= np.sum(vecs*axis,axis=1)>=.5*lengths
        return set(ids["O"][mask])
    frames = [membership(i) for i in range(frame,min(frame+201,401))]
    start = frames[0]
    if not start:
        return []
    radii = {w:np.linalg.norm(diff(xyz[frame,w],xyz[frame,ion])) for w in start}
    median = np.median(list(radii.values()))
    rows = []
    for w in sorted(start):
        r = unit(diff(xyz[frame,w],xyz[frame,ion]))
        a,b = (unit(diff(xyz[frame,w+j],xyz[frame,w])) for j in (1,2))
        wi = ids["O"][ids["O"]!=w]
        nearest_o = min(np.linalg.norm(diff(xyz[frame,wi],xyz[frame,w]),axis=1))
        bit = [radii[w]>median,np.dot(r,axis)>=.75,np.dot(r,unit(a+b))>=.6,nearest_o<=.285,abs(np.dot(r,a)-np.dot(r,b))>=.4]
        masks = [0]*5
        for j,h in enumerate(HORIZONS):
            t = h*4
            if t>=len(frames):
                continue
            present = w in frames[t]
            interval = frames[1:t]
            events = [not present,not present and bool(frames[t]-start),
                      present and any(w not in f for f in interval),
                      present and any(w not in f and f-start for f in interval),
                      present and any(w not in f for f in frames[40:t:40])]
            for k,value in enumerate(events):
                masks[k] += int(value)*(2**j)
        rows.append((w,len(start),int(distance<=.55),sum(2**j for j,b in enumerate(bit) if b),*masks))
    return rows


def geometry(ledger):
    audited = 0
    for seed in SEEDS:
        xyz,idx = trajectory(seed)
        for anchor in (0,7,22,49,50,87,99):
            for ion in idx["Na"]:
                for region in ("shell","cone"):
                    selected = [r for r in ledger[region] if r["seed"]==seed and r["ion"]==ion and r["origin_ps"]==anchor]
                    actual = sorted(tuple(r[k] for k in ("water","occupancy","salt","features","exit","turnover","return_bits","turn_return","coarse_return")) for r in selected)
                    assert direct_row(xyz,idx,4*anchor,ion,region)==actual,(seed,anchor,ion,region)
                    audited += len(actual)
    return audited


def table(x,f,y):
    result = {}
    prior = (sum(y)+.5)/(len(y)+1)
    for c in range(18):
        mask = x==c
        ref = (y[mask].sum()+.5)/(mask.sum()+1) if mask.any() else prior
        for v in (0,1):
            cell = mask & (f==v)
            q = (y[cell].sum()+.5)/(cell.sum()+1) if cell.any() else ref
            # Unit-vector midpoint, normalized before reading the event coordinate.
            v1 = np.array([math.sqrt(ref),math.sqrt(1-ref)])
            v2 = np.array([math.sqrt(q),math.sqrt(1-q)])
            vec = (v1+v2)/np.linalg.norm(v1+v2)
            result[c,v] = (ref,(ref+q)/2,vec[0]**2)
    return np.array([[result[c,v] for v in (0,1)] for c in range(18)])


def scores(x,f,y,g,orig,h,models,salted_model,sx):
    preds = models[x,f]
    loss = (preds-y[:,None])**2
    salt_loss = (salted_model[sx,f]-y[:,None])**2
    sparse = orig%h==0
    order = np.argsort(g,kind="stable")
    parts = np.split(order,np.where(np.diff(g[order]))[0]+1)
    auc = []
    for part in parts:
        yy = y[part].astype(bool)
        if yy.all() or not yy.any():
            continue
        predicted = preds[part,1]
        dif = predicted[yy,None]-predicted[~yy][None,:]
        auc.append(((dif>0)+.5*(dif==0)).mean())
    return {"gain":float((loss[:,0]-loss[:,1]).mean()),"sphere":float((loss[:,1]-loss[:,2]).mean()),
            "salt":float((salt_loss[:,0]-salt_loss[:,1]).mean()),
            "rank":np.mean(auc)-.5 if auc else None,
            "spaced":float((loss[sparse,0]-loss[sparse,1]).mean())},len(auc),loss.mean(axis=0)


def numeric(ledger):
    published = {(int(r["phase"]),int(r["seed"])):r for r in read(OUT/"checks.tsv.gz")}
    frozen = {(r["region"],r["seed"]):r for r in read(OUT/"frozen_50ps.tsv")}
    cards = {int(r["phase"]):r for r in read(OUT/"phases.tsv.gz")}
    ps = read(OUT/"perspectives.tsv.gz")
    assert len(published)==4000 and len(cards)==1000 and len(ps)==8000
    for phase,rows in groupby(ps,key=lambda r:int(r["phase"])):
        assert phase in cards and [r["perspective"] for r in rows]==["Who","What","Where","Why","When","How","If","Can"]
    source = [r for i in range(2) for r in read(ROOT/f"results/first_snapshot/inputs/Na_{i}.tsv.gz")]
    for (reg,h,event,clue),it in groupby(manifest(),key=lambda r:(r["region"],r["horizon_ps"],r["event"],r["feature"])):
        phases = list(it)
        rows = [r for r in ledger[reg] if r["origin_ps"]+h<=100]
        col = lambda k:np.array([r[k] for r in rows])
        x = 2*np.minimum(8,col("occupancy"))
        sx = x+col("salt")
        feature_index = tuple(FEATURES).index(clue)
        f = (col("features")>>feature_index)&1
        y = (col("return_bits" if event=="return" else event)>>HORIZONS.index(h))&1
        seed,orig = col("seed"),col("origin_ps")
        g = (seed*1000+col("ion"))*101+orig
        for s in SEEDS:
            test = seed==s
            a = table(x[~test],f[~test],y[~test])
            b = table(sx[~test],f[~test],y[~test])
            vals,ng,_ = scores(x[test],f[test],y[test],g[test],orig[test],h,a,b,sx[test])
            for spec in phases:
                node = spec["node"]
                pub = published[spec["phase"],s]
                value = vals[node]
                used = test & (orig%h==0) if node=="spaced" else test
                n,k = used.sum(),y[used].sum()
                expected = "insufficient" if n<50 or min(k,n-k)<8 or (node=="rank" and ng<8) else ("pass" if value>1e-12 else "fail")
                assert pub["decision"]==expected and int(pub["water_origins"])==n and int(pub["events"])==k
                assert (pub["value"]=="" if value is None else abs(float(pub["value"])-value)<1e-12)
        for spec in phases:
            counts = Counter(published[spec["phase"],s]["decision"] for s in SEEDS)
            conclusion = ("unresolved" if counts["insufficient"] else "repeated" if counts["pass"]==4 else
                          "failed throughout" if counts["fail"]==4 else "mixed")
            assert cards[spec["phase"]]["conclusion"]==conclusion
        if h!=50 or event!="turnover" or (reg,clue) not in (("shell","neighbor"),("cone","outer")):
            continue
        fitrows = [r for r in source if r["region"]==reg and int(r["anchor"])<32]
        old = lambda k:np.array([int(r[k]) for r in fitrows])
        fixed = table(2*np.minimum(8,old("count")),(old("features")>>feature_index)&1,old("turnover_bits")&1)
        for key in (*SEEDS,"pooled"):
            use = np.full(len(seed),True) if key=="pooled" else seed==key
            vals,ng,avg = scores(x[use],f[use],y[use],g[use],orig[use],50,fixed,fixed,x[use])
            row = frozen[reg,str(key)]
            assert abs(float(row["concordance"])-.5-vals["rank"])<1e-12 and int(row["mixed_groups"])==ng
            assert np.allclose(avg,[float(row[k]) for k in ("occupancy_brier","ordinary_brier","sphere_brier")],rtol=0,atol=1e-12)


if __name__=="__main__":
    ledger = defaultdict(list)
    for seed in SEEDS:
        for r in read(OUT/"cases"/f"{seed}.tsv.gz"):
            ledger[r["region"]].append({k:int(v) for k,v in r.items() if k!="region"})
    n = geometry(ledger)
    numeric(ledger)
    print(f"Verified {n} coordinate-derived rows at 280 ion-origin-region combinations, all 4,000 numbered checks, all conclusions, all perspective slots and both frozen forecasts.")

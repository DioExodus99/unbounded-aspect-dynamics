"""Score the registered questions and the separately frozen 50 ps comparison."""
from collections import Counter, defaultdict
from itertools import groupby
import numpy as np
from design import EVENTS, FEATURES, HERE, HORIZONS, NODES, OUT, ROOT, SEEDS, manifest, read, write
from scoring import fit, load as previous_panels, variables

EPS = 1e-12
STAT = {"gain":"Brier gain over occupancy", "rank":"within-group concordance minus 0.5",
        "sphere":"Brier gain over ordinary", "salt":"Brier gain over salt-adjusted occupancy",
        "spaced":"Brier gain over occupancy at nonoverlapping origins"}


def load_cases():
    by_region = defaultdict(list)
    for seed in SEEDS:
        for row in read(OUT/"cases"/f"{seed}.tsv.gz"):
            by_region[row["region"]].append({k:int(v) for k,v in row.items() if k!="region"})
    return {r:{k:np.array([row[k] for row in rows]) for k in rows[0]} for r,rows in by_region.items()}


def panel(data,region,h):
    rows = data[region]
    valid = rows["origin_ps"]<=100-h
    p = {k:v[valid] for k,v in rows.items()}
    _,g = np.unique(np.column_stack([p[k] for k in ("seed","ion","origin_ps")]),axis=0,return_inverse=True)
    p["group"] = g
    assert np.array_equal(np.bincount(g)[g],p["occupancy"])
    return p


def ranking(groups,y,f,direction):
    _,ix = np.unique(groups,return_inverse=True)
    n = np.bincount(ix)
    pos = np.bincount(ix,weights=y)
    on = np.bincount(ix,weights=f)
    hit = np.bincount(ix,weights=y*f)
    _,first = np.unique(ix,return_index=True)
    use = (pos>0)&(pos<n)
    excess = (direction[first]*(n*hit-pos*on))[use]/(2*(pos*(n-pos))[use])
    return float(excess.mean()) if len(excess) else None,len(excess)


def status(delta,n,positive,rank_groups=None):
    if n<50 or min(positive,n-positive)<8 or (rank_groups is not None and rank_groups<8):
        return "insufficient"
    return "pass" if delta>EPS else "fail"


def tree_scores(p,h,event,feat):
    x = 2*np.minimum(p["occupancy"],8)
    f = (p["features"]>>tuple(FEATURES).index(feat))&1
    y = (p["return_bits" if event=="return" else event]>>HORIZONS.index(h))&1
    output = defaultdict(list)
    for seed in SEEDS:
        test = p["seed"]==seed
        ref,ordinary,sphere = fit(x,f,y,~test)
        sx = x+p["salt"]
        salted,with_clue,_ = fit(sx,f,y,~test)
        a,b,z = [(v-y)**2 for v in (ref[x],ordinary[x,f],sphere[x,f])]
        sg = (salted[sx]-y)**2-(with_clue[sx,f]-y)**2
        rank,ng = ranking(p["group"][test],y[test],f[test],np.sign(ordinary[x[test],1]-ordinary[x[test],0]))
        for node in NODES:
            mask = test & (p["origin_ps"]%h==0) if node=="spaced" else test
            metric = rank if node=="rank" else float((b-z if node=="sphere" else sg if node=="salt" else a-b)[mask].mean())
            n = int(mask.sum())
            positive = int(y[mask].sum())
            output[node].append(dict(seed=seed,water_origins=n,events=positive,
                                     mixed_groups=ng if node=="rank" else "",metric=STAT[node],
                                     value=metric if metric is not None else "",
                                     decision=status(metric,n,positive,ng if node=="rank" else None)))
    return output


def verdict(checks):
    counts = Counter(c["decision"] for c in checks)
    if counts["insufficient"]:
        return "unresolved"
    if counts["pass"]==4:
        return "repeated"
    if counts["fail"]==4:
        return "failed throughout"
    return "mixed"


def questions(spec,checks,decision):
    node = spec["node"]
    scope = f'{spec["region"]} at {spec["horizon_ps"]} ps'
    numbers = ", ".join("unavailable" if c["value"]=="" else f'{c["value"]:+.6g}' for c in checks)
    return [
        ("Who","Whose water trajectory contributes?",f"Each initially eligible sodium ion and its identifiable original waters in the {spec['region']}."),
        ("What",spec["question"],f"Four-seed conclusion: {decision}."),
        ("Where","Where is membership evaluated?",f"Inside the moving 0.32 nm sodium {spec['region']} using minimum images"+(" and the fixed initial chloride axis." if spec["region"]=="cone" else ".")),
        ("Why","Why include this origin clue?",f"Test whether {FEATURES[spec['feature']]} informs {EVENTS[spec['event']]} beyond its specified comparator."),
        ("When","When are predictor and outcome read?",f"Clue at time zero of each eligible window, outcome in the {scope}." + (" Origins spaced by the horizon." if node=="spaced" else " Origins spaced by 1 ps.")),
        ("How","How did each held-out run score?",f"{STAT[node]} in seed order: {numbers}."),
        ("If","If a directional check fails or lacks support, how does it count?",", ".join(str(c["seed"])+" "+c["decision"] for c in checks)+"."),
        ("Can","Can this conclusion be generalized from the four checks?",f"{decision.capitalize()} under the registered four-run rule. Physical validation remains open."),
    ]


def numbered(data):
    cards,checks,perspectives = [],[],[]
    book = manifest()
    registered = read(HERE/"registered.tsv.gz")
    assert registered==[{k:str(v) for k,v in r.items()} for r in book]
    for (region,h,event,feat),group in groupby(book,key=lambda s:(s["region"],s["horizon_ps"],s["event"],s["feature"])):
        output = tree_scores(panel(data,region,h),h,event,feat)
        for s in group:
            runs = output[s["node"]]
            judgment = verdict(runs)
            counts = Counter(c["decision"] for c in runs)
            cards.append(dict(**s,conclusion=judgment,passed=counts["pass"],failed=counts["fail"],insufficient=counts["insufficient"]))
            checks.extend(dict(phase=s["phase"],**c) for c in runs)
            perspectives.extend(dict(phase=s["phase"],perspective=word,question=q,answer=a)
                                for word,q,a in questions(s,runs,judgment))
    write(OUT/"phases.tsv.gz",cards)
    write(OUT/"checks.tsv.gz",checks)
    write(OUT/"perspectives.tsv.gz",perspectives)
    browse = OUT/"browse"
    browse.mkdir(exist_ok=True)
    for k in range(0,len(cards),50):
        group = cards[k:k+50]
        lines = [f'# Phases {group[0]["phase"]}–{group[-1]["phase"]}',"",
                 "Seed order is 32173, 32373, 32573 and 32773. Values are directional Brier gains or within-ion concordance minus 0.5. Positive favors the registered proposition. All quantities are dimensionless.",""]
        for j,s in enumerate(group):
            results = checks[(k+j)*4:(k+j+1)*4]
            values = [f'{r["decision"]} ({r["value"]:+.5g})' if r["value"]!="" else r["decision"] for r in results]
            lines += [f'## Phase {s["phase"]}',"",s["question"],"",
                      f'**{s["conclusion"].capitalize()}.** '+", ".join(values)+".",""]
        (browse/f'{group[0]["phase"]}.md').write_text("\n".join(lines))
    totals = Counter((s["node"],s["conclusion"]) for s in cards)
    write(OUT/"summary.tsv",[dict(node=node,**{k:totals[node,k] for k in
          ("repeated","mixed","failed throughout","unresolved")}) for node in NODES])


def transfer(data):
    previous = previous_panels(ROOT/"results/first_snapshot/inputs")
    scores = []
    for region,feat in (("shell","neighbor"),("cone","outer")):
        old = previous["Na",region]
        gx,gf,gy = variables(old,dict(feature=feat,context="count",horizon_ps=50,target="turnover"))
        base,ordinary,sphere = fit(gx,gf,gy,old.anchor<32)
        p = panel(data,region,50)
        x = 2*np.minimum(p["occupancy"],8)
        f = (p["features"]>>tuple(FEATURES).index(feat))&1
        y = (p["turnover"]>>4)&1
        for key in (*SEEDS,"pooled"):
            select = np.ones(len(x),bool) if key=="pooled" else p["seed"]==key
            b,o,s = [float(((v[select]-y[select])**2).mean()) for v in (base[x],ordinary[x,f],sphere[x,f])]
            rank,ng = ranking(p["group"][select],y[select],f[select],np.sign(ordinary[x[select],1]-ordinary[x[select],0]))
            n,k = int(select.sum()),int(y[select].sum())
            scores.append(dict(region=region,feature=feat,seed=key,water_origins=n,events=k,
                               mixed_groups=ng,occupancy_brier=b,ordinary_brier=o,sphere_brier=s,
                               gain=b-o,concordance="" if rank is None else .5+rank,
                               brier_check=status(b-o,n,k),rank_check=status(rank,n,k,ng)))
    write(OUT/"frozen_50ps.tsv",scores)


def resolution(data):
    p = panel(data,"shell",50)
    kept = ((p["exit"]>>4)&1)==0
    fine = ((p["return_bits"]>>4)&1).astype(bool)
    coarse = ((p["coarse_return"]>>4)&1).astype(bool)
    assert np.all(~coarse|fine) and np.all(~fine|kept)
    rows = []
    for key in (*SEEDS,"pooled"):
        m = np.ones(len(kept),bool) if key=="pooled" else p["seed"]==key
        n,k = int(m.sum()),int((m&kept).sum())
        a,b = int((m&fine).sum()),int((m&coarse).sum())
        rows.append(dict(seed=key,original_cases=n,present_at_50ps=k,fine_returns=a,coarse_returns=b,
                         fine_fraction=a/k,coarse_fraction=b/k,additional=a-b,difference=(a-b)/k))
    write(OUT/"cadence_50ps.tsv",rows)


if __name__=="__main__":
    data = load_cases()
    numbered(data)
    transfer(data)
    resolution(data)

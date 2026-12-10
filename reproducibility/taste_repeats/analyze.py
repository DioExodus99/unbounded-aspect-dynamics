"""Score all numbered questions and the prespecified pooled comparisons."""
import argparse
import csv
import gzip
import io
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.stats import t

from data import ATTR, PATTERNS, PROGRAMS, RECIPES, RULES, profiles, programs, signatures, workbook

NODES = ("repeat shift", "personal agreement", "positive repeatability", "first-answer forecast", "beyond other tastings")
PARENTS = (None, 0, 0, 1, 2)
QUESTIONS = (
    "Does selection become more common on repeat?",
    "Does pairing the same person improve agreement?",
    "Of those selecting at least once, did at least half select twice?",
    "Does the first answer help forecast the repeat for unseen people?",
    "Does the first answer help beyond selections on three other tastings?",
)


def fold_ids(ids):
    return np.array([(int(s.split("_")[-1]) - 1) % 4 for s in ids])


def sphere(a, b):
    d = 1 + a*a + b*b
    x, y, z = 2*a/d, 2*b/d, (d-2)/d
    assert np.allclose([x/(1-z),y/(1-z)], [a,b], atol=1e-12)
    return [x,y,z]


def heldout(x,y,style,fold,mode):
    """Per-person baseline minus augmented squared error, with no test-person fitting."""
    eligible = np.isfinite(x+y)
    if mode == 5:
        eligible &= np.isfinite(style)
    g = np.full(len(y),np.nan)
    for k in range(4):
        train = eligible & (fold != k)
        test = eligible & (fold == k)
        if not train.any() or not test.any():
            continue
        marginal = (1 + y[train].sum())/(2 + train.sum())
        for count in (range(4) if mode == 5 else (0,)):
            cell = train & (style == count) if mode == 5 else train
            target = test & (style == count) if mode == 5 else test
            prior = (y[cell].sum()+4*marginal)/(cell.sum()+4) if mode == 5 else marginal
            for value in (0,1):
                grp = cell & (x == value)
                p = (y[grp].sum()+4*prior)/(grp.sum()+4)
                take = target & (x == value)
                g[take] = (y[take]-prior)**2 - (y[take]-p)**2
    return g


def values_for_recipe(arr, index, attr, pattern):
    features = signatures(arr[:,:,attr,:])[:,:,pattern]
    recipe = RECIPES[index]
    x,y = [features[:,PROGRAMS.index(n)] for n in (recipe,recipe+"_2")]
    others = [PROGRAMS.index(s) for s in RECIPES if s != recipe]
    return x,y,features[:,others].sum(axis=1)


def tree_scores(x,y,style,fold):
    scores = [[] for _ in range(5)]
    details = []
    gains = [heldout(x,y,style,fold,mode) for mode in (4,5)]
    for k in range(4):
        eligible = (fold == k) & np.isfinite(x+y)
        a,b = x[eligible],y[eligible]
        n = len(a)
        both = int((a*b).sum())
        union = int(np.maximum(a,b).sum())
        first,repeat = int(a.sum()),int(b.sum())
        neither = n-union
        same = both+neither
        if n:
            scores[0].append((repeat-first)/n)
            point = sphere(first/n,repeat/n)
        else:
            scores[0].append(None)
            point = None
        if n >= 2:
            unrelated = (first*repeat+(n-first)*(n-repeat)-same)/(n*(n-1))
            scores[1].append(same/n-unrelated)
            assert np.isclose(scores[1][-1], 2*(both*n-first*repeat)/(n*(n-1)))
        else:
            scores[1].append(None)
        scores[2].append(both/union-.5 if union else None)
        ns = []
        for j,g in enumerate(gains,3):
            v = g[(fold == k) & np.isfinite(g)]
            scores[j].append(float(v.mean()) if len(v) else None)
            ns.append(len(v))
        details.append(dict(n=n,first=first,repeat=repeat,both=both,union=union,DNE=point,forecast_n=ns))
    return scores,details


def interval(v):
    return float(t.ppf(.975,len(v)-1)*np.std(v,ddof=1)/np.sqrt(len(v)))


def descript(v,fold):
    avg = float(np.mean(v))
    margin = interval(v)
    return dict(mean=avg,ci=[avg-margin,avg+margin],n=len(v),fold_means=[float(v[fold==k].mean()) for k in range(4)])


def pooled_gain(arr,fold,mode):
    gains = []
    for j in range(4):
        x,y,s = values_for_recipe(arr,j,0,2)
        gains.append(heldout(x,y,s,fold,mode))
    return np.array(gains).mean(axis=0)


def focal(methods, recipes, exclusions):
    ids, a = methods[0]
    fold = fold_ids(ids)
    idx = [PROGRAMS.index(n) for r in RECIPES for n in (r,r+"_2")]
    starts = a[:,idx,0,0].mean(axis=1)
    finishes = a[:,idx,0,2].mean(axis=1)
    nosalt = [s for s in PROGRAMS[:14] if np.max(recipes[s][:,0]) == 0]
    assert nosalt == ["S04","S05"]
    background = a[:,[PROGRAMS.index(s) for s in nosalt],0,0].mean(axis=1)
    comparisons = list(itertools.combinations(PROGRAMS[:14],2))
    exact = [(u,v) for u,v in comparisons if np.array_equal(recipes[u][:10],recipes[v][:10])]
    changed = [(u,v) for u,v in exact if not np.array_equal(recipes[u][10:,0],recipes[v][10:,0])]
    out = dict(people=len(ids),exclusions=exclusions,first_pct=float(starts.mean()),finish_pct=float(finishes.mean()),
               no_salt_first=float(background.mean()),first_n=int((starts*8).sum()),finish_n=int((finishes*8).sum()),
               no_salt_first_n=int((background*2).sum()),finish_minus_begin=descript(finishes-starts,fold),
               early_late_salt_minus_no_salt=descript(starts-background,fold),unique_pairs=len(comparisons),
               matched_prefix=exact,changed_salt=changed)
    out["programmed_salt_bins"]={s:(np.flatnonzero(recipes[s][:,0])+1).tolist() for s in RECIPES}
    for mode in (4,5):
        v = pooled_gain(a,fold,mode)
        deleted = []
        for j in range(len(ids)):
            keep = np.arange(len(ids)) != j
            deleted.append(pooled_gain(a[keep],fold[keep],mode).mean())
        se = np.sqrt((len(ids)-1)/len(ids)*np.square(deleted-np.mean(deleted)).sum())
        margin = float(t.ppf(.975,len(ids)-1)*se)
        out[f"brier_{mode}"] = dict(gain=float(v.mean()),folds=[float(v[fold==k].mean()) for k in range(4)],
                                    ci=[v.mean()-margin,v.mean()+margin])
    return out


def save_gz(path,records):
    with io.StringIO(newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
        path.write_bytes(gzip.compress(stream.getvalue().encode(),mtime=0))


def sign(v):
    return "?" if v is None else "+" if v>1e-12 else "-" if v< -1e-12 else "0"


def run(input_file,out):
    sheets = workbook(input_file)
    physical = programs(sheets["Stimuli"])
    methods, exclusions = profiles(sheets)
    out.mkdir(parents=True,exist_ok=True)
    stats = focal(methods,physical,exclusions)
    cards, trees = [], []
    for j,h,r,p in itertools.product(range(4),range(8),range(5),range(5)):
        ids,arr = methods[r]
        x,y,s = values_for_recipe(arr,j,h,p)
        scores,details = tree_scores(x,y,s,fold_ids(ids))
        root = 46198+len(cards)
        trees.append(dict(root=root,fold_data=json.dumps(details,separators=(",",":"))))
        for node,vs in enumerate(scores):
            parent = 46197 if PARENTS[node] is None else root+PARENTS[node]
            row = dict(phase=root+node,parent=parent,root=root,program=RECIPES[j],attribute=ATTR[h],rule=RULES[r],
                       pattern=PATTERNS[p],question=QUESTIONS[node],node=NODES[node],
                       signs="".join(map(sign,vs)))
            row.update({f"group{i+1}":"" if z is None else f"{z:.12g}" for i,z in enumerate(vs)})
            denom = [(d["union"] if node==2 else d["forecast_n"][node-3] if node>=3 else d["n"]) for d in details]
            row["denominators"] = ",".join(map(str,denom))
            cards.append(row)
    save_gz(out/"phases.tsv.gz",cards)
    save_gz(out/"trees.tsv.gz",trees)
    browse = out/"browse"
    browse.mkdir(exist_ok=True)
    for i in range(0,len(cards),250):
        group=cards[i:i+250]
        with (browse/f"{group[0]['phase']}-{group[-1]['phase']}.tsv").open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(group[0]),delimiter="\t",lineterminator="\n")
            w.writeheader()
            w.writerows(group)
    stats["phases"]=len(cards)
    stats["trees"]=len(trees)
    stats["supported_checks"]=sum(4-c["signs"].count("?") for c in cards)
    stats["by_node"]={name:{"four_positive":sum(c["node"]==name and c["signs"]=="++++" for c in cards),
                           "incomplete":sum(c["node"]==name and "?" in c["signs"] for c in cards)}
                      for name in NODES}
    (out/"summary.json").write_text(json.dumps(stats,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("output",type=Path)
    p.add_argument("--workbook",type=Path)
    a=p.parse_args()
    run(a.workbook,a.output)

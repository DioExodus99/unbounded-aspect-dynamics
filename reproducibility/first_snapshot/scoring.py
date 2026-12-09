"""Fit origin-only probability models and score each registered window."""
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from plan import CONTEXTS, FEATURES, read

EPS = 1e-12
WINDOWS = range(4)
NCTX = 18


@dataclass
class Panel:
    anchor: np.ndarray
    ion: np.ndarray
    count: np.ndarray
    contexts: np.ndarray
    features: np.ndarray
    exit_bits: np.ndarray
    turnover_bits: np.ndarray
    group: np.ndarray
    first: np.ndarray


def load(inputs):
    panels={}
    for species in ("Na","K"):
        rows=[r for i in range(4) for r in read(inputs/f"{species}_{i}.tsv.gz")]
        for region in ("cone","shell"):
            group=[r for r in rows if r["region"]==region]
            def col(k):
                return np.array([int(r[k]) for r in group])
            anchor,ion=col("anchor"),col("ion")
            _,first,inverse = np.unique(np.stack((anchor,ion),axis=1),axis=0,
                                         return_index=True,return_inverse=True)
            assert np.array_equal(np.bincount(inverse),col("count")[first])
            panels[species,region]=Panel(anchor,ion,col("count"),col("contexts"),col("features"),
                                         col("exit_bits"),col("turnover_bits"),inverse,first)
    return panels


def variables(panel,spec):
    bit=tuple(FEATURES).index(spec["feature"])
    feature=(panel.features>>bit)&1
    context=np.minimum(panel.count,8)*2
    extra=tuple(CONTEXTS).index(spec["context"])-1
    if extra>=0:
        context+=(panel.contexts>>extra)&1
    step=(50,100,200).index(int(spec["horizon_ps"]))
    target=(getattr(panel,spec["target"]+"_bits")>>step)&1
    return context,feature,target


def fit(x,f,y,mask):
    codes=x[mask]*2+f[mask]
    n=np.bincount(codes,minlength=2*NCTX).reshape(NCTX,2)
    h=np.bincount(codes,weights=y[mask],minlength=2*NCTX).reshape(NCTX,2)
    total=(h.sum()+.5)/(n.sum()+1)
    cn=n.sum(axis=1)
    base=np.where(cn,(h.sum(axis=1)+.5)/(cn+1),total)
    clue=np.where(n,(h+.5)/(n+1),base[:,None])
    ordinary=(clue+base[:,None])/2
    angle=(np.arcsin(np.sqrt(clue))+np.arcsin(np.sqrt(base[:,None])))/2
    return base,ordinary,np.sin(angle)**2


def rank_groups(p,x,f,y,table):
    size=p.count[p.first]
    pos=np.bincount(p.group,weights=y).astype(int)
    on=np.bincount(p.group,weights=f).astype(int)
    hits=np.bincount(p.group,weights=y*f).astype(int)
    signed=np.sign(table[x[p.first],1]-table[x[p.first],0])
    usable=(pos>0)&(pos<size)
    excess=np.zeros(len(size))
    excess[usable]=signed[usable]*(size[usable]*hits[usable]-pos[usable]*on[usable])/(2*pos[usable]*(size[usable]-pos[usable]))
    return dict(n=size,pos=pos,on=on,hits=hits,sign=signed,usable=usable,excess=excess,
                anchor=p.anchor[p.first])


def evaluate(spec,panels,detail=False):
    species,region=spec["species"],spec["region"]
    p=panels[species,region]
    x,f,y=variables(p,spec)
    train=p.anchor<32
    ref,ordinary,sphere=fit(x,f,y,train)
    loss=lambda q:(q-y)**2
    start_gain=loss(ref[x])-loss(ordinary[x,f])
    shape_gain=loss(ordinary[x,f])-loss(sphere[x,f])
    ranking=rank_groups(p,x,f,y,ordinary)
    ion_gain=np.zeros(len(y))
    for parity in (0,1):
        fold=p.ion%2==parity
        b,cl,_=fit(x,f,y,train & ~fold)
        ion_gain[fold]=((b[x[fold]]-y[fold])**2-(cl[x[fold],f[fold]]-y[fold])**2)
    other=panels["K" if species=="Na" else "Na",region]
    rb,ro,_=fit(*variables(other,spec),other.anchor<32)
    cross_gain=loss(rb[x])-loss(ro[x,f])
    checks=[[] for _ in range(5)]
    for w in WINDOWS:
        lo=32+8*w
        rows=(p.anchor>=lo)&(p.anchor<lo+8)
        groups=(ranking["anchor"]>=lo)&(ranking["anchor"]<lo+8)&ranking["usable"]
        n=int(rows.sum());pos=int(y[rows].sum());ng=int(groups.sum())
        values=[start_gain[rows].mean(),ranking["excess"][groups].mean() if ng else None,
                shape_gain[rows].mean(),ion_gain[rows].mean(),cross_gain[rows].mean()]
        for k,v in enumerate(values):
            adequate=n>=50 and min(pos,n-pos)>=8 and (k!=1 or ng>=8)
            checks[k].append(dict(window=w+1,start_anchor=lo,end_anchor=lo+7,water_cases=n,events=pos,
                                  informative_groups=ng,value=None if v is None else float(v),
                                  status="insufficient" if not adequate else "pass" if v>EPS else "fail"))
    if detail:
        return p,x,f,y,ref[x],ordinary[x,f],sphere[x,f],start_gain,ranking
    return checks


def primary(spec,panels):
    p,x,f,y,ref,ordinary,sphere,gain,rank=evaluate(spec,panels,detail=True)
    late=p.anchor>=32
    usable=rank["usable"]&(rank["anchor"]>=32)
    block=(p.anchor[late]-32)//4
    group_block=(rank["anchor"][usable]-32)//4
    def resample(values,index,draw):
        sums=np.bincount(index,weights=values,minlength=8)
        counts=np.bincount(index,minlength=8)
        return sums[draw].sum(axis=1)/counts[draw].sum(axis=1)
    draw=np.random.default_rng(29173).integers(0,8,size=(2000,8))
    bsample=resample(gain[late],block,draw)
    rsample=.5+resample(rank["excess"][usable],group_block,draw)
    n,m,b,sign=[rank[k][usable] for k in ("n","pos","on","sign")]
    observed=rank["excess"][usable].mean()
    rng=np.random.default_rng(29174)
    at_least=0
    for start in range(0,9999,200):
        batch=min(200,9999-start)
        hits=rng.hypergeometric(m,n-m,b,size=(batch,len(n)))
        null=(sign*(n*hits-m*b)/(2*m*(n-m))).mean(axis=1)
        at_least+=int((null>=observed-1e-14).sum())
    return dict(phase=spec["phase"],species=spec["species"],test_waters=int(late.sum()),
                test_ions=len(np.unique(p.ion[late])),events=int(y[late].sum()),informative_groups=int(usable.sum()),
                event_rate=y[late].mean(),base_brier=np.mean((ref[late]-y[late])**2),
                ordinary_brier=np.mean((ordinary[late]-y[late])**2),sphere_brier=np.mean((sphere[late]-y[late])**2),
                brier_gain=gain[late].mean(),brier_gain_block_95=np.quantile(bsample,[.025,.975]).tolist(),
                concordance=.5+observed,concordance_block_95=np.quantile(rsample,[.025,.975]).tolist(),
                permutation_exceedances=at_least,permutation_trials=9999,permutation_p=(1+at_least)/10000)

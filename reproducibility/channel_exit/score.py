"""Compare chronological within-species and across-species forecasts using the frozen protocol."""
import argparse
import csv
import gzip
from pathlib import Path
import sys

import numpy as np

ROOT=Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT/"reproducibility"/"pump_series"))
from shared import decode_sphere, fit

MODELS=("prevalence","water_fraction","water_angle","dne","position","position_angle",
        "position_width","position_dne","position_fraction_width","position_angle25")
SPECIES=("Na","K")
TRAIN=4+np.arange(250)*(471-4)//249
TEST=516+np.arange(250)*(983-516)//249


def load_rows(path):
    with gzip.open(path,"rt") as file:
        rows=list(csv.DictReader(file,delimiter="\t"))
    integers=("frame","atom_1based","W32","P32","W25","P25","exit_confirmation_delay","available_future_frames")
    decimals=("r_nm","z_nm","dr4_nm","dz4_nm","width_nm")
    for r in rows:
        for key in integers:r[key]=int(r[key])
        for key in decimals:r[key]=float(r[key]) if r[key] else np.nan
    return rows


def features(rows):
    def col(k):return np.array([r[k] for r in rows],float)[:,None]
    def fraction(size):
        w,p=col("W"+size),col("P"+size)
        return (w+0.5)/(w+p+1)
    q=fraction("32");a=np.arcsin(np.sqrt(q));b=col("width_nm")
    angle25=np.arcsin(np.sqrt(fraction("25")))
    pair=decode_sphere(np.hstack((a,b)))
    pos=np.hstack([col(k) for k in ("r_nm","z_nm","dr4_nm","dz4_nm")])
    return dict(water_fraction=q,water_angle=a,dne=pair,position=pos,position_angle=np.hstack((pos,a)),
                position_width=np.hstack((pos,b)),position_dne=np.hstack((pos,pair)),
                position_fraction_width=np.hstack((pos,q,b)),position_angle25=np.hstack((pos,angle25)))


def outcome(rows,h):
    return np.array([0<r["exit_confirmation_delay"]<=h for r in rows],int)


def predictions(train,test,h):
    y=outcome(train,h);xt=features(test)
    probs={"prevalence":np.full(len(test),(y.sum()+0.5)/(len(train)+1))}
    for model,x in features(train).items():
        probs[model]=fit(x,y,xt[model])
    return probs


def table(path,rows):
    with path.open("w",newline="") as handle:
        writer=csv.DictWriter(handle,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:(f"{v:.9f}" if isinstance(v,(float,np.floating)) else v) for k,v in row.items()})


def score(inputs,out):
    data=load_rows(inputs/"readings.tsv.gz")
    with (inputs/"visits.tsv").open() as f:visits=list(csv.DictReader(f,delimiter="\t"))
    train_ticks=set(TRAIN);test_ticks=set(TEST)
    early={s:[r for r in data if r["species"]==s and r["frame"] in train_ticks] for s in SPECIES}
    late={s:[r for r in data if r["species"]==s and r["frame"] in test_ticks] for s in SPECIES}
    phases=[];individual=[];scores=[];inventories=[]
    for si,s in enumerate(SPECIES):
        test=late[s];train=early[s];other=SPECIES[1-si]
        ids=np.array([r["frame"] for r in test]);eligible=np.unique(ids)
        all_s=[r for r in data if r["species"]==s]
        spells=[v for v in visits if v["species"]==s]
        inventories.append(dict(species=s,frames=1024,distinct_ions_inside=len({r["atom_1based"] for r in all_s}),
                                inside_ion_frames=len(all_s),inside_visits=len(spells),
                                confirmed_exits=sum(bool(v["exit_confirmed_at"]) for v in spells),
                                training_ion_anchors=len(train),test_ion_anchors=len(test),
                                distinct_test_ions=len({r["atom_1based"] for r in test}),
                                ions_in_train_and_test=len({r["atom_1based"] for r in train} & {r["atom_1based"] for r in test}),
                                empty_test_checkpoints=250-len(eligible)))
        for hi,h in enumerate((10,40)):
            y=outcome(test,h)
            phase_id={int(t):13059+si*500+hi*250+i for i,t in enumerate(TEST)}
            for t in TEST:
                selected=ids==t;n=int(selected.sum())
                phases.append(dict(phase=phase_id[t],species=s,frame=int(t),relative_ns=t*0.05,horizon_ns=h*.05,
                                   eligible_ions=n,departures=int(y[selected].sum()),remained=n-int(y[selected].sum()),
                                   status="scored" if n else "no_ion_inside"))
            for split,tr in (("within",train),("cross",early[other])):
                train_species=s if split=="within" else other
                probs=predictions(tr,test,h) if tr and test else None
                for i,r in enumerate(test):
                    individual.append(dict(phase=phase_id[r["frame"]],transfer=split,trained_on=train_species,
                                           species=s,atom_1based=r["atom_1based"],frame=r["frame"],
                                           outcome=y[i],**{m:probs[m][i] if probs else "NA" for m in MODELS}))
                for m in MODELS:
                    losses=(probs[m]-y)**2 if probs else None
                    scores.append(dict(species=s,transfer=split,horizon_ns=h*.05,model=m,n_train=len(tr),
                                       train_positive=int(outcome(tr,h).sum()),n_test=len(test),
                                       test_positive=int(y.sum()), distinct_test_exits=len({(r["atom_1based"],r["frame"]+r["exit_confirmation_delay"])
                                           for r in test if 0<r["exit_confirmation_delay"]<=h}),test_checkpoints=len(eligible),
                                       brier=float(losses.mean()) if probs else "NA",
                                       equal_checkpoint_brier=float(np.mean([losses[ids==t].mean() for t in eligible])) if probs else "NA"))
    assert [r["phase"] for r in phases]==list(range(13059,14059))
    out.mkdir(exist_ok=True,parents=True)
    table(out/"phases.tsv",phases);table(out/"predictions.tsv",individual)
    table(out/"scores.tsv",scores);table(out/"inventory.tsv",inventories)
    perspectives=[]
    for r in phases:
        n=r["eligible_ions"];exit_count=r["departures"]
        perspectives.append(dict(phase=r["phase"],who=f"Which ions were at risk? All {n} {r['species']} ions inside at this checkpoint.",
            what=f"What happened? {exit_count} sustained departures and {r['remained']} without a confirmed departure within the horizon.",
            where="Where? Within 1.00 nm of the four Glu178 backbone landmarks in the NavMs filter.",
            why="Why compare readings? Current depth can explain apparent hydration effects if water and position covary.",
            when=f"When? {r['relative_ns']:.2f} ns into the excerpt, looking ahead {r['horizon_ns']:.2f} ns.",
            how="How? Track the same topology index, require two outside frames, and score probabilities from early training data.",
            if_question="If no ion is present, can the phase be scored? No. The checkpoint is recorded as empty." if not n else
                        "If an ion returns after a confirmed departure, does the label change? No. A confirmed departure still counts."))
    table(out/"questions.tsv",perspectives)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,default=ROOT/"results"/"channel_exit"/"inputs")
    p.add_argument("--out",type=Path,default=ROOT/"results"/"channel_exit")
    args=p.parse_args();score(args.inputs,args.out)

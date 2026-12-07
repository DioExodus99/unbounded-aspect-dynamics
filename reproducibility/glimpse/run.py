"""Recompute 300 phase reports and their within-protocol summaries."""
import argparse
import csv
import hashlib
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from assistant import assistant_phases,read
from behavior import words,gabors
from records import word_records,gabor_records,matched_pairs
from signals import eeg_phases
from stimuli import generate

HERE=Path(__file__).resolve().parent
PROJECT=HERE.parents[1]
FIELDS=["phase","family","case","comparison","left_label","right_label","unit","n_left","n_right","amplitude","filter_side","filter_tilt","left","right","encoded_right","gap","detail","source"]


def save_table(path,rows,fields):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def printed(x,unit):
    if x is None:
        return "unavailable"
    if unit=="fraction":
        return f"{x:.1%}"
    if unit=="binary score":
        return str(int(x))
    return f"{x:.4f} {unit}"


def calc(row):
    l,r=row["left"],row["right"]
    row["gap"]=None if l is None or r is None else l-r
    row["encoded_right"]=None if r is None else 2**r
    if r is not None:
        assert math.isclose(math.log2(row["encoded_right"]),r,abs_tol=1e-12)


def phase_note(row):
    l,r=row["left"],row["right"]
    unit=row["unit"]
    encoded=row["encoded_right"]
    e="unavailable" if encoded is None else f"{encoded:.8g}"
    direct=" ∣ ".join("unavailable" if x is None else f"{x:.6g}" for x in (l,r))
    delta="unavailable" if row["gap"] is None else f"{row['gap']:+.6g}"
    phase=row["phase"]
    return (f"# Phase {phase} — {row['comparison']}\n\n**{row['case'].capitalize()}.** {row['detail']}\n\n"
            "| Reading | Value | Source observations |\n| --- | ---: | ---: |\n"
            f"| {row['left_label']} | {printed(l,unit)} | {row['n_left']} |\n"
            f"| {row['right_label']} | {printed(r,unit)} | {row['n_right']} |\n\n"
            f"The direct DNE pair is **[{direct}]** in {unit} units. Its signed difference is {delta}. "
            f"The base-two encoding of the right coordinate is {e}, after division by one stated unit.\n\n"
            f"[Study source or displayed stimulus]({row['source']}) · [Series results and interpretation](../GLIMPSE_653_952.md) "
            "· [Protocol](../../reproducibility/glimpse/PROTOCOL.md)\n")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("word_sources","gabor_sources","epochs","output"):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    human=gabor_records(args.gabor_sources)
    manifest=HERE/"epoch_manifest.tsv"
    selected={(a,b): (c,d) for a,b,c,d in matched_pairs(human)}
    observed=read(manifest)
    assert len(observed)==len(selected)*2
    assert {(int(r["person"]),int(r["pair"]),int(r["seen"]),int(r["onset_sample"])) for r in observed}=={
        (a,b,s,v) for (a,b),(c,d) in selected.items() for s,v in ((1,c),(0,d))}
    sensitivity=[]
    rows=words(word_records(args.word_sources))+gabors(human)+eeg_phases(args.gabor_sources,args.epochs,manifest,sensitivity)
    with TemporaryDirectory() as tmp:
        pictures=Path(tmp)
        generate(pictures)
        for f in read(PROJECT/"results/glimpse/stimulus_hashes.tsv"):
            assert hashlib.sha256((pictures/f["file"]).read_bytes()).hexdigest()==f["sha256"]
        rows+=assistant_phases(pictures,PROJECT/"results/glimpse/frozen_responses.tsv")
    rows.sort(key=lambda r:r["phase"])
    assert [r["phase"] for r in rows]==list(range(653,953))
    notes=args.output/"notes/glimpse"
    results=args.output/"results/glimpse"
    notes.mkdir(parents=True,exist_ok=True)
    results.mkdir(parents=True,exist_ok=True)
    save_table(results/"eeg_reference_check.tsv",sensitivity,list(sensitivity[0]))
    for row in rows:
        calc(row)
        (notes/f"PHASE_{row['phase']}.md").write_text(phase_note(row),encoding="utf-8")
    save_table(results/"comparisons.tsv",rows,FIELDS)
    groups=[rows[i:i+20] for i in range(0,180,20)]+[rows[i:i+5] for i in range(180,240,5)]
    summaries=[]
    rng=np.random.default_rng(952653)
    for block in groups:
        valid=[r for r in block if r["gap"] is not None]
        pairs=np.array([[r["left"],r["right"]] for r in valid],dtype=float)
        assert len(pairs)>0
        effect=pairs[:,0]-pairs[:,1]
        lo,hi=np.percentile(effect[rng.integers(0,len(valid),size=(10000,len(valid)))].mean(axis=1),[2.5,97.5])
        l,r=pairs.mean(axis=0)
        encoded=np.exp(np.mean([np.log(x["encoded_right"]) for x in valid]))
        assert math.isclose(math.log2(encoded),r,abs_tol=1e-12)
        summaries.append(dict(first=block[0]["phase"],last=block[-1]["phase"],comparison=block[0]["comparison"],
                              eligible=len(valid),planned=len(block),left=l,right=r,encoded_right=encoded,
                              gap=effect.mean(),low=lo,high=hi,positive=int((effect>0).sum())))
    save_table(results/"human_summaries.tsv",summaries,list(summaries[0]))
    unseen=[r for r in rows if 813<=r["phase"]<=832 and r["gap"] is not None]
    balanced=np.array([(r["left"]+r["right"])/2 for r in unseen])
    draws=balanced[rng.integers(0,len(balanced),size=(10000,len(balanced)))].mean(axis=1)
    audit=[dict(observers=len(balanced),mean_balanced_accuracy=balanced.mean(),
                low=np.percentile(draws,2.5),high=np.percentile(draws,97.5),
                above_half=int((balanced>.5).sum()),equal_half=int((balanced==.5).sum()))]
    save_table(results/"unseen_balanced_accuracy.tsv",audit,list(audit[0]))
    scores=[]
    for level in (0,7,14,28,56):
        subset=[r for r in rows if r.get("amplitude")==level]
        scores.append(dict(amplitude=level,items=len(subset),assistant_side=sum(r["left"] for r in subset),
                           assistant_tilt=sum(r["right"] for r in subset),assistant_both=sum(r["left"]*r["right"] for r in subset),
                           template_side=sum(r["filter_side"] for r in subset),template_tilt=sum(r["filter_tilt"] for r in subset),
                           template_both=sum(r["filter_side"]*r["filter_tilt"] for r in subset)))
    save_table(results/"assistant_by_amplitude.tsv",scores,list(scores[0]))


if __name__=="__main__":
    main()

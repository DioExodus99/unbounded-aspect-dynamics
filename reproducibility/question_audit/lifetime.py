"""Repeat archived ion-lifetime tests on a fixed, independent set of simulated draws."""
import csv
import gzip
import hashlib
import sys
from collections import Counter
from pathlib import Path
from statistics import median

import numpy as np

from sample_checks import ROOT, Split, tree
from score import SCORERS, decide
sys.path.insert(0, str(ROOT/"reproducibility/pair_lifetime"))
from model import FREQ, fit_spectrum, loss_shape, rate_fit
sys.path.insert(0, str(ROOT/"reproducibility/distinct_questions"))
from scoring import score as score_distinct

OUT = ROOT / "results/question_audit"
SPANS = (.08, .2, .5, 1.)
CONDITIONS = ("clean","moderate","strong_mask","rotation_changes","biased_K")


def read(path):
    with (gzip.open if path.suffix == ".gz" else open)(path,"rt") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write(name, rows):
    with (OUT/name).open("w") as f:
        writer = csv.DictWriter(f, rows[0], delimiter="\t",lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def panel(draws=range(11,31), crossed=False):
    systems = read(ROOT/"reproducibility/pair_lifetime/source_systems.tsv")
    old = read(ROOT/"results/pair_lifetime/phases.tsv")
    archived = {(r["system"],float(r["max_free_M"]),r["condition"],int(r["draw"])):r for r in old}
    cutoffs = [median(float(r[k]) for r in old if int(r["draw"])%2) for k in ("true_rot0_ns","true_kon_per_M_ns")]
    rows = []
    for salt,s in enumerate(systems):
        for j,span in enumerate(SPANS):
            x = np.linspace(.01,span,6)
            for cond in CONDITIONS + (("mask_and_bias",) if crossed else ()):
                for draw in ((*range(1,3), *draws) if not crossed else draws):
                    mask = cond in ("strong_mask","mask_and_bias")
                    biased = cond in ("biased_K","mask_and_bias")
                    rng = np.random.default_rng([15159,7,salt,draw])
                    scales = np.exp(rng.uniform(np.log(.8),np.log(1.25),3))
                    rot,kon,koff = scales*np.array([float(s["tau_rot_ps"])/1000,float(s["kon_per_M_ns"]),float(s["koff_per_ns"])])
                    k = kon/koff*(1.5 if biased else 1)
                    rotation = rot*(1+.75*x) if cond=="rotation_changes" else rot
                    tau = 1/(1/rotation+koff+kon*x)
                    ratio = 30 if mask else 0 if cond=="clean" else 1
                    expected = loss_shape(tau)+(ratio/(4*np.pi*tau))[:,None]/FREQ
                    noise = np.random.default_rng([15159,11,salt,draw,j]).normal(size=expected.shape)
                    obs = expected + (0 if cond=="clean" else .02)*np.maximum(expected,.05)*noise
                    fits = [fit_spectrum(o) for o in obs]
                    rates = 1/np.array([v[0] for v in fits])
                    hit = any(v[3] for v in fits)
                    o = rate_fit(x,rates,k,"ordinary")
                    u = rate_fit(x,rates,k,"sphere")
                    ok = not (o["boundary"] or hit) and abs(np.log(o["lifetime_ns"]*koff))<=np.log(2)
                    abstain = hit or u["boundary"]
                    clues = (span>=.5,mask,rot>cutoffs[0],kon>cutoffs[1],biased)
                    outcomes = (ok,abstain)
                    bits = lambda values: "".join(str(int(v)) for v in values)
                    if draw<11:
                        original=archived[s["system"],span,cond,draw]
                        assert outcomes == (original["ordinary_success"]=="True",original["sphere_unresolved"]=="True")
                    else:
                        rows.append(dict(system=s["system"],span=span,condition=cond,draw=draw,clues=bits(clues),outcomes=bits(outcomes)))
    assert len(rows)==(2400 if crossed else 2000)
    write("lifetime_crossed_inputs.tsv" if crossed else "lifetime_fresh_inputs.tsv",rows)
    return rows


def calculate(rows):
    groups = {}
    sets = {"cal":[],"eval":[]}
    for r in rows:
        split = "cal" if r["draw"]%2 else "eval"
        block = int.from_bytes(hashlib.sha256(f"lifetime/{r['draw']}".encode()).digest()[:4],"big")%4
        sets[split].append((list(map(int,r["clues"])),list(map(int,r["outcomes"])),block))
    flat = []
    compressed = {}
    for split, records in sets.items():
        x,y,fold=map(np.asarray,zip(*records))
        for idx,(bits,outcome,_) in enumerate(records):
            flat.append((str(idx),split,bits,outcome))
        for target in range(2):
            groups["lifetime",target,split] = tree.Sample(x,y[:,target],fold)
            by_pattern = {}
            for bits,outcome,_ in records:
                key="".join(map(str,bits))
                acc=by_pattern.setdefault(key,[0]*4)
                hit,other=outcome[target],outcome[1-target]
                for i,v in enumerate((1,hit,other,hit*other)):
                    acc[i]+=v
            compressed[target,split]=by_pattern
    result,cache = [],{}
    for folder,file,field in [("distinct_questions","tests.tsv","decision"),("question_series","phases.tsv.gz","compound"),("question_tree","series.tsv.gz","compound")]:
        for r in read(ROOT/"results"/folder/file):
            if r["domain"]!="lifetime" or r[field] not in ("insufficient","undetermined"):
                continue
            spec={**r,"a":int(r["a"]),"b":int(r["b"]) if r["b"] else None,"target":int(r["target"])}
            flags,selection="","fixed"
            if folder=="distinct_questions":
                answer=score_distinct(spec,flat)
                verdict,flags=answer["decision"],answer["evidence"]
            elif folder=="question_series":
                pair=[Split(compressed[spec["target"],s],spec["a"],spec["b"],r["rule"]) for s in ("cal","eval")]
                checks=SCORERS[r["method"]](*pair)
                verdict=decide(checks)[1]
                flags=",".join(c.status for c in checks)
            else:
                if r["tree"] not in cache:
                    cache[r["tree"]]=tree.archive_tree(spec,groups)
                i=("root","present","absent","present_followup","absent_followup").index(r["slot"])
                checks,desc,third,fourth,route=cache[r["tree"]][i]
                match=str(third)==r["third"]
                if i in (1,2):
                    for sign in ("+1","-1"):
                        if "direction "+sign in r["route_detail"]:
                            match &= "direction "+sign in desc
                    if "direction +0" in r["route_detail"]:
                        selection="original direction undefined"
                if i in (3,4):
                    match &= str(fourth)==r["fourth"] and route==r["route"]
                verdict=decide(checks)[1] if match else "changed selection"
                if not match:
                    selection="new calibration selected a different clue, direction or route"
                flags=",".join(c.status for c in checks) if match else "not comparable"
            result.append(dict(phase=r["phase"],original_question=r["question"],original_decision=r[field],fresh_decision=verdict,selection=selection,checks_or_evidence=flags))
    assert len(result)==70
    write("lifetime_fresh_verdicts.tsv",result)
    print(Counter(x["fresh_decision"] for x in result))


if __name__=="__main__":
    if "--crossed" in sys.argv:
        rows = panel(range(31,51), crossed=True)
        flat = [(str(i),"cal" if r["draw"]%2 else "eval",list(map(int,r["clues"])),list(map(int,r["outcomes"]))) for i,r in enumerate(rows)]
        results = []
        for r in read(ROOT/"results/distinct_questions/tests.tsv"):
            if int(r["phase"]) in (19694,19704,19744,19754):
                spec = {**r, **{k:int(r[k]) for k in ("a","b","target")}}
                answer = score_distinct(spec,flat)
                assert int(answer["support"])>=5
                results.append(dict(phase=r["phase"],question=r["question"],extended_decision=answer["decision"],support=answer["support"],cells=answer["evidence"]))
        assert len(results)==4
        write("lifetime_crossed_verdicts.tsv",results)
    else:
        calculate(panel())

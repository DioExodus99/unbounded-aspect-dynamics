"""Independent, standard-library verification using the public research checkout."""
import argparse
import csv
import hashlib
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def verify_root(out):
    lines=(out/"phase_records.jsonl").read_bytes().splitlines()
    phases=[json.loads(line)["phase"] for line in lines]
    assert phases==list(range(2455,3455))
    meta=json.loads((out/"merkle.json").read_text())
    def reduce_level(lines):
        nodes=[hashlib.new("sha256",bytes([0])+line).digest() for line in lines]
        while len(nodes)>1:
            nodes=[hashlib.new("sha256",bytes([1])+nodes[i]+nodes[min(i+1,len(nodes)-1)]).digest()
                   for i in range(0,len(nodes),2)]
        return nodes[0].hex()
    assert reduce_level(lines)==meta["root"]
    assert reduce_level([lines[0].replace(b'"phase":2455',b'"phase":2454')]+lines[1:])==meta["changed_first_phase_root"]
    return meta["root"]


def geometry_labels(tx,ty):
    directions=((0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1))
    values=[]
    for y in range(4):
        for x in range(4):
            for dx,dy in directions:
                right=(tx-4*x)*dy-(ty-4*y)*dx>0
                front=(tx-4*x)*dx+(ty-4*y)*dy>0
                values.append((right,front))
    return values


def audit_memory(out):
    rows=read(out/"memory.tsv")
    labels_by_target={}
    total=0
    for block in range(16):
        buf=(out/"decoded"/f"block_{block:02}.bin").read_bytes()
        assert len(buf)==256*192
        counts=[[0,0,0] for _ in range(192)]
        for trial in range(256):
            prefix=b"UAD/refine256/v1/"+block.to_bytes(2,"big")+trial.to_bytes(2,"big")
            seed=int(hashlib.sha256(prefix+b"/schedule").hexdigest(),16)
            rng=random.Random(seed)
            rng.sample(range(128),65)
            truth=rng.sample(range(128),64)[0]
            target=(4*rng.randrange(4)+1,4*rng.randrange(4)+2)
            if target not in labels_by_target:
                labels_by_target[target]=geometry_labels(*target)
            labels=labels_by_target[target]
            for j, pose in enumerate(buf[192*trial:192*(trial+1)]):
                counts[j][0]+=labels[pose][0]==labels[truth][0]
                counts[j][1]+=labels[pose]==labels[truth]
                counts[j][2]+=pose==truth
        assert len(rows)==16*192
        for j,r in enumerate(rows[block*192:(block+1)*192]):
            assert int(r["block"])==block
            assert counts[j]==[int(r[k]) for k in ("side","joint","pose")]
        total+=len(buf)
    return total


def audit_attention(out):
    cases=read(out/"attention.tsv")
    for r in cases:
        seed,n,flips,anchor=(int(r[k]) for k in ("seed","load","flips","selected"))
        prefix=b"UAD/refine256/v1/"+(32000+seed).to_bytes(2,"big")+bytes(2)
        book=[int.from_bytes(hashlib.sha256(prefix+b"/code/"+bytes([i])).digest(),"big") for i in range(n)]
        rng=random.Random(int(hashlib.sha256(prefix+b"/schedule").hexdigest(),16))
        rng.sample(range(128),65)
        rng.sample(range(128),64)
        rng.randrange(4)
        rng.randrange(4)
        order=rng.sample(range(256),256)
        cue=book[anchor]^sum(2**i for i in order[:flips])
        mass=[math.exp(16-(cue^key).bit_count()/8) for key in book]
        denominator=math.fsum([1.,1.]+mass)
        assert abs(float(r["A"])-mass[0]/denominator)<2e-14
        assert abs(float(r["B"])-mass[1]/denominator)<2e-14
        assert float(r["future"])==0
    return len(cases)


def audit_forecasts(out, sources):
    predictions=read(out/"human_predictions.tsv")
    scores=read(out/"human_scores.tsv")
    tuning=read(out/"source_tuning.tsv")
    obs={r["phase"]:r for r in read(out/"human_outcomes.tsv")}
    assert len(predictions)==554*8 and len(obs)==554 and len(tuning)==390
    assert Counter(r["outcome"]=="NA" for r in obs.values())=={False:543,True:11}
    for r in predictions:
        prob=[float(r[k]) for k in ("negative","without_detail","detail")]
        assert all(0<=v<=1 for v in prob) and abs(sum(prob)-1)<2e-12
        assert bool(int(r["scored"]))==(obs[r["phase"]]["outcome"]!="NA")
    for r in scores:
        if not r["model"].endswith("_fit"):
            continue
        train=[t for t in tuning if t["target"]==r["target"] and t["geometry"]==r["model"].split("_")[0]]
        assert len(train)==65 and all(t["source"]!=r["target"] for t in train)
        best=min(float(t["brier"]) for t in train)
        weight=min((float(t["weight"]) for t in train if float(t["brier"])<=best+1e-13),
                   key=lambda x:(abs(x-.5),x))
        assert weight==float(r["weight"])
    if sources:
        from zipfile import ZipFile
        from io import TextIOWrapper
        people={}
        for study,start in (("zhang",2455),("oudiette",2763)):
            with ZipFile(sources/(study+".zip")) as z:
                member=next(k for k in z.namelist() if k.endswith("Records.csv") and "__MACOSX" not in k)
                with z.open(member) as f:
                    data=list(csv.DictReader(TextIOWrapper(f,encoding="utf-8-sig")))
            data.sort(key=lambda r:hashlib.sha256(("UAD POV 1455 / "+r["Case ID"]).encode()).digest())
            for i,r in enumerate(data,start):
                try:
                    y=str(int(float(r["Experience"])))
                except ValueError:
                    y="NA"
                assert y==obs[str(i)]["outcome"]
                people[str(i)]=r["Subject ID"]
        for r in scores:
            losses=defaultdict(list)
            for row in predictions:
                if row["model"]!=r["model"] or row["target"]!=r["target"] or row["scored"]=="0":
                    continue
                y=int(obs[row["phase"]]["outcome"])
                p=[float(row[k]) for k in ("negative","without_detail","detail")]
                losses[people[row["phase"]]].append(sum((p[i]-int(i==y))**2 for i in range(3)))
            empirical=sum(sum(v)/len(v) for v in losses.values())/len(losses)
            assert len(losses)==int(r["people"]) and abs(empirical-float(r["category_brier"]))<3e-12


def run(out,sources):
    h=verify_root(out)
    memory=audit_memory(out)
    attention=audit_attention(out)
    audit_forecasts(out,sources)
    responses=read(out/"session.tsv")
    scenes=read(out/"spatial.tsv")[:60]
    assert all(responses[int(r["scene"])-1][r["condition"]]==r["assistant"] for r in scenes)
    manifest=read(out/"phase_manifest.tsv")
    repo=Path(__file__).resolve().parents[2]
    for row in manifest:
        file,anchor=row["path"].split("#")
        assert anchor=="phase-"+row["phase"] and ("## Phase "+row["phase"]+"\n") in (repo/file).read_text()
    print(f"{len(manifest)} phases, {memory} decoded poses, {attention} attention interventions, "
          f"{len(scenes)} frozen spatial answers. Root {h}.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    p.add_argument("--sources",type=Path)
    args=p.parse_args()
    run(args.out,args.sources)

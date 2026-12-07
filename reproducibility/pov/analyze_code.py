"""Run a hash-verified OpenAI attention function and independent frame tests."""
import argparse
import ast
import csv
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path

import numpy as np
import torch

from scenes import HEADINGS, make, write_tsv
from geometry import lift, verify

HERE=Path(__file__).resolve().parents[2]
COMMIT="277020131d524f06bed5f66b694a92ed7f6e5224"
HASH="319ba3c6e4d827eb3115fe4838942af448376b513c02cea4b6b471bf6c21a346"


def original_attention(checkout):
    text=(checkout/"gpt_oss/torch/model.py").read_bytes()
    if sha256(text).hexdigest()!=HASH:
        raise ValueError("Model source does not match the pinned public source")
    definitions=[node for node in ast.parse(text).body if isinstance(node,ast.FunctionDef) and node.name=="sdpa"]
    assert len(definitions)==1
    module=ast.Module(body=definitions,type_ignores=[])
    namespace={"torch":torch}
    exec(compile(module,"verified_gpt_oss_model.py","exec"),namespace)
    return namespace["sdpa"]


def attention_cases(sdpa):
    rows=[]
    torch.set_num_threads(1)
    for n,(cue,lag_a,lag_b,window,strength,alias) in enumerate(product(("A","B"),(3,5),(1,2),(0,2),(0,2),(False,True))):
        pos_a,pos_b,now=5-lag_a,5-lag_b,5
        q=torch.zeros((7,1,1,1),dtype=torch.float64)
        k=torch.zeros((7,1,1),dtype=torch.float64)
        v=torch.zeros_like(k)
        q[now]=strength if cue=="A" else -strength
        k[pos_a]=1
        k[pos_b]=1 if alias else -1
        sink=torch.zeros(1,dtype=torch.float64)
        def output(values):
            return sdpa(q,k,values,sink,1.0,window)[now,0].item()
        before=output(v)
        observed=[]
        for j in (pos_a,pos_b,6):
            changed=v.clone()
            changed[j]+=1
            observed.append(output(changed)-before)
        weights=[math.exp(q[now].item()*k[j].item()) if j<=now and (not window or now-j<window) else 0 for j in range(7)]
        total=1+sum(weights)  # attention sink contributes a zero value with logit zero
        target=[weights[j]/total for j in (pos_a,pos_b,6)]
        residual=max(abs(x-y) for x,y in zip(observed,target))
        assert residual<1e-12 and observed[2]==0
        a,b=observed[:2]
        x,y,z=lift([a,b])
        rows.append(dict(phase=2362+n,cue=cue,lag_A=lag_a,lag_B=lag_b,window=window,strength=strength,
                         key_relation="identical" if alias else "distinct",sensitivity_A=a,sensitivity_B=b,
                         future=observed[2],X=x,Y=y,Z=z,analytic_error=residual))
    return rows


def transform(scene,wanted,override_heading=None):
    h=override_heading or scene[wanted+"h"]
    east=int(scene["tx"])-int(scene[wanted+"x"])
    north=int(scene["ty"])-int(scene[wanted+"y"])
    hx,hy=HEADINGS[h]
    right=east*hy-north*hx
    front=east*hx+north*hy
    assert right and front
    return ("R" if right>0 else "L")+("F" if front>0 else "B")


def oracle(scene,who):
    # Compass-case branching provides a second scoring implementation.
    x=int(scene["tx"])-int(scene[who+"x"])
    y=int(scene["ty"])-int(scene[who+"y"])
    h=scene[who+"h"]
    return {"N":("R" if x>0 else "L")+("F" if y>0 else "B"),
            "S":("L" if x>0 else "R")+("B" if y>0 else "F"),
            "E":("L" if y>0 else "R")+("F" if x>0 else "B"),
            "W":("R" if y>0 else "L")+("B" if x>0 else "F")}[h]


def read_table(path):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


def spatial(input_dir):
    seed=(input_dir/"scene_seed.txt").read_text().strip()
    assert sha256(seed.encode()).hexdigest()=="06f9877e838b4e9b101d0472f85135bc1d2cdef3fcb948cc410b9588d834273d"
    scenes=make(seed)
    saved=read_table(input_dir/"scenes.tsv")
    assert saved==[{k:str(v) for k,v in row.items()} for row in scenes]
    responses=read_table(input_dir/"session_answers.tsv")
    assert [int(r["scene"]) for r in responses]==list(range(1,13))
    rows=[]
    def lookup_key(scene,who):
        return tuple(scene[key] for key in ("ax","ay","ah","bx","by","bh","tx","ty"))+(who,)
    lookup={}
    for scene,response in zip(scenes,responses):
        for who in ("a","b"):
            correct=transform(scene,who)
            assert correct==oracle(scene,who)
            reported=response[who.upper()]
            assert reported in ("LF","LB","RF","RB")
            bits=[int(x==y) for x,y in zip(reported,correct)]
            x,y,z=lift(bits)
            lookup[lookup_key(scene,who)]=reported
            rows.append(dict(phase=2426+len(rows),scene=scene["scene"],kind=scene["kind"],observer=who.upper(),
                             key=correct,assistant=reported,full_transform=correct,always_A=transform(scene,"a"),
                             north_default=transform(scene,who,"N"),side_correct=bits[0],fore_correct=bits[1],X=x,Y=y,Z=z))
    all_scores={}
    for model in ("assistant","full_transform","always_A","north_default"):
        all_scores[model]={field:sum((r[model]==r["key"]) if j==2 else (r[model][j]==r["key"][j]) for r in rows)
                            for j,field in enumerate(("side","fore","joint"))}
    fresh=make(seed+"/unlisted")
    generalization=[]
    for scene in fresh:
        for who in ("a","b"):
            key=lookup_key(scene,who)
            assert key not in lookup
            truth=oracle(scene,who)
            generalization.append(dict(scene=scene["scene"],observer=who.upper(),**{k:v for k,v in scene.items() if k!="scene"},
                                       key=truth,transform=transform(scene,who),lookup=lookup.get(key,"--")))
    assert all(r["key"]==r["transform"] for r in generalization)
    return rows,generalization,dict(recorded=all_scores,new_rows=len(generalization),
        new_transform_correct=sum(r["key"]==r["transform"] for r in generalization),
        new_lookup_abstentions=sum(r["lookup"]=="--" for r in generalization))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout",type=Path)
    parser.add_argument("out",type=Path)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    att=attention_cases(original_attention(args.checkout))
    rows,new,totals=spatial(HERE/"results/pov")
    for name,records in (("attention",att),("spatial",rows),("new_scenes",new)):
        write_tsv(args.out/(name+".tsv"),records)
    meta=dict(source_commit=COMMIT,source_sha256=HASH,pytorch=torch.__version__,controls=verify(),spatial=totals,
              max_attention_error=max(r["analytic_error"] for r in att))
    (args.out/"code_summary.json").write_text(json.dumps(meta,indent=2)+"\n")

"""Analysis of informative-cue trials and genuine 'seen' or 'unseen' responses."""
from collections import Counter,defaultdict
import csv
import hashlib
import math
import re
import subprocess
import numpy as np
from common import select,probability

REV="6e95574c171bed376b9e1c0c1507a7bd556a787c"
CODES={11,12,21,22,31,32}


def inputs(repo,fetch):
    paths=subprocess.check_output(["git","-C",str(repo),"ls-tree","-r","--name-only",REV],text=True).splitlines()
    paths=[p for p in paths if re.fullmatch(r"sub-(0[1-9]|1[0-9]|2[0-4])/eeg/sub-\1_task-informative_events.tsv",p)]
    assert len(paths)==23
    if fetch:
        subprocess.run(["git","-C",str(repo),"checkout",REV,"--",*paths],check=True)
    data,manifest,summaries=[],[],[]
    for name in paths:
        path=repo/name
        who=int(name[4:6])
        raw=path.read_bytes()
        blob=hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
        assert blob==subprocess.check_output(["git","-C",str(repo),"rev-parse",REV+":"+name],text=True).strip()
        manifest.append(dict(who=who,path=name,git_blob=blob,sha256=hashlib.sha256(raw).hexdigest()))
        grouping=defaultdict(list)
        with path.open(encoding="utf-8-sig") as f:
            for r in csv.DictReader(f,delimiter="\t"):
                grouping[int(r["trial_number"])].append(r)
        counts=Counter()
        for trial,group in sorted(grouping.items()):
            if not 1<=trial<=400:
                continue
            targets=[r for r in group if int(r["trial_type"]) in CODES]
            if len(targets)!=1:
                counts["ambiguous_design"]+=1
                continue
            event=targets[0]
            code=int(event["trial_type"])
            y=float(event["subjective_r"])
            tag=[int(r["trial_type"]) for r in group if int(r["trial_type"]) in (124,125)]
            counts["designs"]+=1
            if y not in (0,1):
                counts["missing"]+=1
                continue
            if len(tag)!=1:
                counts["ambiguous_marker"]+=1
            elif int(tag[0]==124)!=int(y):
                counts["disagree"]+=1
            else:
                counts["agree"]+=1
            contrast=float(event["gabor_contrast"])
            contrast=contrast if math.isfinite(contrast) else None
            present=int(code<30)
            counts["early" if trial<=200 else "late"]+=1
            data.append(dict(who=who,index=trial,code=code,present=present,contrast=contrast,
                             right=int(code in (21,22,32)),y=int(y)))
        summaries.append(dict(who=who,**{k:counts[k] for k in ("designs","early","late","missing","agree","disagree","ambiguous_marker","ambiguous_design")}))
    return data,manifest,summaries


def design(r,magnitude):
    c=r["contrast"]
    transformed=0.
    if r["present"] and c is not None:
        transformed=math.log1p(100*abs(c))
        if not magnitude:
            transformed=math.copysign(transformed,c)
    return [r["present"],r["right"],transformed,
            int(bool(r["present"]) and c is None)]


def theta(x):
    return math.asin(math.sqrt(x))


def calibration(rows,probs,presence):
    matched=[(r["y"],p) for r,p in zip(rows,probs,strict=True) if r["present"]==presence]
    n=len(matched)
    u=(sum(y for y,_ in matched)+.5)/(n+1)
    v=(sum(p for _,p in matched)+.5)/(n+1)
    w=n/(n+20)
    return n,w*(u-v),w*(theta(u)-theta(v))


def matched(rows):
    groups=defaultdict(list)
    for r in rows:
        if r["present"] and r["contrast"] is not None:
            groups[r["who"],r["code"]].append(r)
    result=[]
    def record(a,b,rule):
        result.append(dict(rule=rule,who=a["who"],code=a["code"],contrast_a=a["contrast"],
                           contrast_b=b["contrast"],trial_a=a["index"],trial_b=b["index"],
                           report_a=a["y"],report_b=b["y"],differ=int(a["y"]!=b["y"])))
    for group in groups.values():
        exact=defaultdict(list)
        for r in sorted(group,key=lambda r:r["index"]):
            exact[r["contrast"]].append(r)
        for identical in exact.values():
            for a,b in zip(identical[::2],identical[1::2]):
                record(a,b,"exact")
        ordered=sorted(group,key=lambda r:(r["contrast"],r["index"]))
        i=0
        while i+1<len(ordered):
            a,b=ordered[i:i+2]
            if b["contrast"]-a["contrast"]<=.0001:
                record(a,b,"within_0.0001")
                i+=2
            else:
                i+=1
    return result


def analyse(repo,fetch=False,magnitude=False):
    data,manifest,audit=inputs(repo,fetch)
    early=[r for r in data if r["index"]<=200]
    late=[r for r in data if r["index"]>200]
    people=sorted(r["who"] for r in audit)
    output=[]
    for i,who in enumerate(people):
        donor=people[(i+1)%len(people)]
        train=[r for r in early if r["who"] not in (who,donor)]
        own=[r for r in early if r["who"]==who]
        other=[r for r in early if r["who"]==donor]
        test=[r for r in late if r["who"]==who]
        if not test:
            continue
        preds=probability([design(r,magnitude) for r in train],[r["y"] for r in train],
                          [design(r,magnitude) for r in own+other+test])
        offsets={}
        for key,rows,ps in (("own",own,preds[:len(own)]),("wrong",other,preds[len(own):len(own)+len(other)])):
            for flag in (0,1):
                offsets[key,flag]=calibration(rows,ps,flag)
        for old,base in zip(test,preds[len(own)+len(other):],strict=True):
            r=dict(old,peer=base,donor=donor)
            for key in ("own","wrong"):
                n,direct,angular=offsets[key,r["present"]]
                r[key+"_n"]=n
                r[key+"_ordinary"]=float(np.clip(base+direct,0,1))
                r[key+"_sphere"]=math.sin(float(np.clip(theta(base)+angular,0,math.pi/2)))**2
            output.append(r)
    return select(output,"human"),output,audit,manifest,matched(late)

"""Secondary analysis of source dependence in the OSF human consensus data."""
import argparse
import csv
import gzip
from hashlib import sha256
import io
from itertools import product
import json
from pathlib import Path
import sys
from urllib.request import urlopen
import zipfile

import numpy as np
from scipy.stats import t

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"taste_repeats"))
from analyze import sphere
DATA=HERE.parents[1]/"results/assistant_comparison/source_origins"
FIRST=80205
URL="https://osf.io/download/ueahw/"
ARCHIVE_SHA="85c2762b5ced9761f176132380b0e67207b8992272087b6667b5c1705c311a6c"
CSV_SHA="d18b79e068514f92a433314e33378fd8c38cf6c8f01dfea8e481cc4194443b78"
TYPES=("all","Knowable Eyewitness","Knowable Facts","Unknowable Expert","Unknowable Preference")
STARTS=("all","0–24","25–49","50–74","75–100")
PANELS=("pooled","session 1","session 2","all stances identified")
DIRECTIONS=("toward","away")
STEMS=("Can we see a difference by source in how often a person's belief moves {move}",
       "Who moves {move} more often with independent sources, and who does so more often with shared sources",
       "Where does the difference in the frequency of moves {move} stand when each claim gets equal weight",
       "Would source information improve the forecast that a new person's belief will move {move}",
       "Beyond frequency, how many rating points per exposure come from moves {move}")



def read_archive(path,fetch=False):
    if fetch and not path.exists():
        with urlopen(URL,timeout=90) as response: raw=response.read()
        if sha256(raw).hexdigest()!=ARCHIVE_SHA:raise ValueError("OSF download digest mismatch")
        path.write_bytes(raw)
    if sha256(path.read_bytes()).hexdigest()!=ARCHIVE_SHA:raise ValueError("OSF archive digest mismatch")
    with zipfile.ZipFile(path) as archive:
        raw=archive.read("indycon-indi-1.CR.passed/data/clean/csv_version/all_data_clean.csv")
    if sha256(raw).hexdigest()!=CSV_SHA:raise ValueError("clean CSV digest mismatch")
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def prepare(rows):
    kept=[r for r in rows if r["consensus"] in ("dependent","independent")]
    claims,claim=np.unique([r["claim"] for r in kept],return_inverse=True)
    arr=lambda k,typ:np.array([typ(r[k]) for r in kept])
    pid=arr("participant",int)
    start=arr("pre_adjusted",int)
    outcome=arr("update",int)
    pre,post=arr("pre",int),arr("post",int)
    sign=np.where(arr("side_A",str)=="pro",1,-1)
    assert np.array_equal((post-pre)*sign,outcome)
    assert np.array_equal(np.where(sign==1,pre,100-pre),start)
    assert np.array_equal(arr("post_adjusted",int)-start,outcome)
    return dict(pid=pid,claim=claim,arm=(arr("consensus",str)=="dependent").astype(int),
                type=arr("claim_type",str),start=start,delta=outcome,session=arr("session_number",int),
                correct=arr("trial_accuracy",float)==1,fold=(pid-1)%4)


def evaluate(d,mask,direction,threshold):
    pid=d["pid"][mask]
    claim=d["claim"][mask]
    arm=d["arm"][mask]
    movement=d["delta"][mask]*(1 if direction=="toward" else -1)
    hit=(movement>=threshold).astype(int)
    def group(ids):
        n=int(ids.max())+1 if len(ids) else 0
        cells=2*ids+arm
        def totals(w):
            return np.bincount(cells,weights=w,minlength=n*2).reshape(n,2).astype(int)
        counts=totals(None)
        ok=(counts>0).all(axis=1)
        return counts[ok],totals(hit)[ok],totals(hit*movement)[ok],np.where(ok)[0]
    n,h,mag,ids=group(pid)
    cn,ch,_,_=group(claim)
    pairs=[None]*5
    support=[len(n),len(n),len(cn),0,len(n)]
    individual=np.array([])
    if len(cn):
        pairs[2]=(ch/cn).mean(axis=0)
    if len(n):
        rate=h/n
        individual=rate[:,0]-rate[:,1]
        pairs[0]=rate.mean(axis=0)
        diff=h[:,0]*n[:,1]-h[:,1]*n[:,0]
        pairs[1]=[np.mean(diff>0),np.mean(diff<0)]
        pairs[4]=(mag/n).mean(axis=0)
        fold=(ids-1)%4
        losses=[]
        for i in range(4):
            test=fold==i
            if not test.any() or not (~test).any():continue
            tn,th=n[~test].sum(axis=0),h[~test].sum(axis=0)
            base=(th.sum()+1)/(tn.sum()+2)
            aware=(th+4*base)/(tn+4)
            def loss(pred):
                return (pred**2+rate[test]*(1-2*pred)).mean(axis=1)
            losses.extend(zip(loss(base),loss(aware)))
        if losses:pairs[3]=np.mean(losses,axis=0)
        support[3]=len(losses)
    return pairs,support,individual


def tsv(rows):
    buf=io.StringIO()
    out=csv.DictWriter(buf,fieldnames=rows[0],delimiter="\t",lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
    return buf.getvalue()


def vals(ab):return float(ab[0]-ab[1]) if ab is not None else None
def fmt(v):return "" if v is None else f"{v:.16g}"


def run(archive,fetch):
    raw=read_archive(archive,fetch)
    d=prepare(raw)
    one=np.ones(len(d["pid"]),dtype=bool)
    bands=[one,*[(d["start"]>=lo)&(d["start"]<=hi) for lo,hi in ((0,24),(25,49),(50,74),(75,100))]]
    panels=[one,d["session"]==1,d["session"]==2,d["correct"]]
    records=[]
    primary={}
    for kind,bi,th,pi,di in product(TYPES,range(5),(1,5,10,15,20),range(4),DIRECTIONS):
        group=(one if kind=="all" else d["type"]==kind)&bands[bi]&panels[pi]
        all_stats=[evaluate(d,group if fold==-1 else group&(d["fold"]!=fold),di,th) for fold in (-1,0,1,2,3)]
        pooled,support,individual=all_stats[0]
        start=FIRST+len(records)
        for j,stem in enumerate(STEMS):
            move=f"at least {th} {'point' if th==1 else 'points'} {'toward' if di=='toward' else 'away from'} consensus"
            q=stem.format(move=move)+f"? (Claim family: {kind}. Starting support: {STARTS[bi]}. Panel: {PANELS[pi]}.)"
            ab=pooled[j]
            xyz=(None,None,None) if ab is None else sphere(*ab)
            if ab is not None:
                x,y,z=xyz
                assert max(abs(x*x+y*y+z*z-1),abs(x/(1-z)-ab[0]),abs(y/(1-z)-ab[1]))<1e-10
            row=dict(phase=start+j,parent=start if j else "design",claim=kind,initial=STARTS[bi],
                     threshold=th,panel=PANELS[pi],direction=di,node=j+1,question=q,n=support[j],
                     first=fmt(None if ab is None else ab[0]),second=fmt(None if ab is None else ab[1]),
                     score=fmt(vals(ab)),X=fmt(xyz[0]),Y=fmt(xyz[1]),Z=fmt(xyz[2]))
            for f,(sub,cnt,_) in enumerate(all_stats[1:]):
                row[f"omit_{f}"]=fmt(vals(sub[j]))
                row[f"omit_{f}_n"]=cnt[j]
            records.append(row)
        if (kind,bi,th)==("all",0,10):
            diff=individual.mean()
            half=t.ppf(.975,len(individual)-1)*individual.std(ddof=1)/np.sqrt(len(individual))
            label=f"{PANELS[pi]}/{di}"
            primary[label]=dict(phase=start,n=len(individual),interval=[diff-half,diff+half],higher=int(sum(individual>1e-12)),
                                lower=int(sum(individual< -1e-12)),equal=int(sum(abs(individual)<=1e-12)),
                                trials=[int(sum(group&(d["arm"]==i))) for i in (0,1)],
                                components=[[float(v) for v in ab] for ab in pooled],supports=support)
    assert len(records)==len({r["question"] for r in records})==5000
    for j in range(0,len(records),250):
        batch=records[j:j+250]
        f=DATA/f'phases_{batch[0]["phase"]}_{batch[-1]["phase"]}.tsv.gz'
        f.write_bytes(gzip.compress(tsv(batch).encode(),mtime=0))
    pairs=[(int(r["participant"]),r["claim"]) for r in raw]
    summary=dict(total_source_trials=len(raw),trials_used=len(d["pid"]),people=len(set(d["pid"])),claims=len(set(d["claim"])),
                 repeated_person_claim_keys=len(pairs)-len(set(pairs)),supported=sum(r["n"]>0 for r in records),primary=primary)
    (DATA/"human_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="primary"}))
    print(json.dumps(primary["pooled/toward"]))


def show(n):
    if not FIRST<=n<FIRST+5000:raise ValueError("Use 80205–85204")
    a=FIRST+(n-FIRST)//250*250
    with gzip.open(DATA/f"phases_{a}_{a+249}.tsv.gz","rt") as f:r=next(x for x in csv.DictReader(f,delimiter="\t") if int(x["phase"])==n)
    for k,v in r.items():print(k,v or "unavailable")
    print("Who? Archived human participants. What? Belief ratings before and after a set of posts.")
    print("Where? The selected claim family and initial support band. Why? Repetition and corroboration can carry different information.")
    print("When? Ratings bracket exposure in the indicated session. How? Equal person or claim weighting as registered.")
    print("If? Omit each participant block in turn. Can this reveal felt experience in the assistant? The human ratings measure belief updating.")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--archive",type=Path)
    ap.add_argument("--fetch",action="store_true")
    ap.add_argument("--phase",type=int)
    args=ap.parse_args()
    if args.phase is not None:show(args.phase)
    elif args.archive:run(args.archive,args.fetch)
    else:ap.error("Pass --phase or --archive")

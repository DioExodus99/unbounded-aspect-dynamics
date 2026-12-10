"""Independent scorer: enumerate actual sides and message text directly, grouping by reader."""
import csv
from collections import defaultdict
import gzip
from itertools import product
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]/"results/assistant_comparison/testimony"


def outcomes(p,stale,faith,view,alt,pattern):
    joint=defaultdict(lambda:defaultdict(int))
    for start,end,message in product("LR",repeat=3):
        for stamp,cred in product(("new","old"),("unverified","valid")):
            speaker_read=end if stamp=="new" else start
            wrong=message!=speaker_read
            switch=start!=end
            if pattern is not None and (switch,wrong)!=pattern: continue
            mass=(p if switch else 10-p)*(stale if stamp=="old" else 10-stale)*(8-faith if wrong else faith)
            if not mass: continue
            target=message if (stamp,cred)==("new","valid") else start
            rival=start if alt=="keep_initial" else message
            record=(start,message,stamp if view in ("both","stamp") else "",cred if view in ("both","credential") else "")
            joint[record][target,rival,end,stamp,cred]+=mass
    if not joint:return None
    n=right=alt_right=cert0=cert1=source=ask=loc=using=0
    for events in joint.values():
        total=sum(events.values())
        n+=total
        def masses(i):
            return [sum(w for e,w in events.items() if e[i]==v) for v in "LR"]
        t,u,l=map(masses,(0,1,2))
        right+=max(t)
        alt_right+=max(u)
        flags={e[0]==e[1] for e in events}
        if flags=={False}:cert0+=total
        if flags=={True}:cert1+=total
        source+=total-sum(min(v,w) for v,w in zip(t,u))/2
        alternatives=[]
        for col in (3,4):
            loss=0
            for label in {e[col] for e in events}:
                loss+=min(sum(w for e,w in events.items() if e[col]==label and e[0]==v) for v in "LR")
            alternatives.append(total-loss)
        ask+=max(alternatives)
        loc+=max(l)
        best=[i for i in (0,1) if t[i]==max(t)]
        using+=sum(l[i] for i in best)/len(best)
    return [(right/n,alt_right/n),(cert0/n,cert1/n),(source/n,.5),(ask/n,right/n),(loc/n,using/n)]


def run():
    rows=[]
    for path in sorted(ROOT.glob("phases_*.tsv.gz")):
        with gzip.open(path,"rt") as f:rows.extend(csv.DictReader(f,delimiter="\t"))
    assert len({r["question"] for r in rows})==5000 and [int(r["phase"]) for r in rows]==list(range(75205,80205))
    maxerr=missing=0
    for j in range(0,len(rows),5):
        h=rows[j]
        args=(round(float(h["p"])*10),round(float(h["stale"])*10),round(float(h["fidelity"])*8),h["view"],h["rival"])
        checks=[outcomes(*args,k) for k in (None,*product((False,True),repeat=2))]
        for i,r in enumerate(rows[j:j+5]):
            assert int(r["node"])==i+1 and r["parent"]==("design" if i==0 else h["phase"])
            for col,d in zip(("score","check_00","check_01","check_10","check_11"),checks):
                if d is None:
                    assert r[col]==""
                    missing+=1
                    continue
                a,b=d[i]
                maxerr=max(maxerr,abs(float(r[col])-(a+b if i==1 else a-b)))
            a,b=checks[0][i]
            x,y,z=(float(r[k]) for k in ("X","Y","Z"))
            maxerr=max(maxerr,abs(a-float(r["first"])),abs(b-float(r["second"])),abs(x/(1-z)-a),abs(y/(1-z)-b),abs(x*x+y*y+z*z-1))
    assert maxerr<5e-11 and missing==2000
    result=dict(phases=5000,supported_conditional_checks=20000-missing,impossible_conditional_checks=missing,max_residual=maxerr)
    (ROOT/"verification.json").write_text(json.dumps(result,indent=2)+"\n")
    print(result)


if __name__=="__main__":run()

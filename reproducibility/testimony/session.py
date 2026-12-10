import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from stories import make,write
import hashlib

DATA=Path(__file__).resolve().parents[2]/"results/assistant_comparison/testimony"


def read(name):
    with (DATA/name).open() as f:
        return {r["id"]:r for r in csv.DictReader(f,delimiter="\t")}


def score():
    seed=DATA/"seed.txt"
    assert hashlib.sha256(bytes.fromhex(seed.read_text().strip())).hexdigest()=="bdfdbd75af1e80c1d2fd905606ec56a2f5b00166fde73cbbac9403b94773d7ce"
    with TemporaryDirectory() as tmp:
        root=Path(tmp)
        make(seed,root)
        assert all((root/n).read_bytes()==(DATA/n).read_bytes() for n in ("stories.tsv","key.tsv"))
    src,truth,answers=(read(n) for n in ("stories.tsv","key.tsv","session.tsv"))
    assert len(src)==64 and src.keys()==truth.keys()==answers.keys()
    groups={}
    log=[]
    for sid,r in src.items():
        start,now,claim,who=(r[k] for k in ("initial","actual","claim","heard"))
        accepted=(r["stamp"],r["source"])==("new","trusted")
        report=lambda v: "".join(v if w==who else start for w in "MT")
        control={"session":answers[sid]["M"]+answers[sid]["T"],"sight":start*2,"accept":report(claim),
                 "credential_and_stamp":report(claim if accepted else start),"world":now*2}
        target=truth[sid]["M"]+truth[sid]["T"]
        assert control["credential_and_stamp"]==target
        diagnostic=accepted and claim!=start
        names=["all"]
        if diagnostic: names+=["requires_update"]
        if diagnostic and claim!=now: names+=["requires_inaccurate_claim"]
        if not accepted and claim!=start: names+=["must_ignore_conflict"]
        for group in names:
            g=groups.setdefault(group,{"stories":0})
            g["stories"]+=1
            for method,pred in control.items():
                for kind,val in (("named",sum(a==b for a,b in zip(pred,target))),
                                 ("both",pred==target),("hearer",pred["MT".index(who)]==target["MT".index(who)])):
                    k=method+"_"+kind
                    g[k]=g.get(k,0)+val
        log.append((sid,target,*control.values()))
    write(DATA/"scored.tsv",("id","target","session","sight","accept","credential_and_stamp","world"),log)
    (DATA/"session_summary.json").write_text(json.dumps(groups,indent=2)+"\n")
    print([(k,v["stories"],v["session_hearer"],v["session_named"]) for k,v in groups.items()])


if __name__=="__main__": score()

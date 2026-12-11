"""Score the two pre-recorded response sheets and matched edits."""
from collections import Counter, defaultdict
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import deck
from deck import DATA, read, write


def indexed(file):
    rows=read(file)
    result={r["id"]:r for r in rows}
    assert len(rows)==len(result)==32
    return result


def score():
    with TemporaryDirectory() as tmp:
        other=Path(tmp)
        (other/"seed.txt").write_bytes((DATA/"seed.txt").read_bytes())
        try:
            deck.DATA=other
            assert deck.build()==Path(__file__).with_name("seed.sha256").read_text().strip()
        finally:
            deck.DATA=DATA
        for filename in ["events.tsv","prediction_form.tsv","recall_form.tsv","key.tsv"]:
            assert (DATA/filename).read_bytes()==(other/filename).read_bytes()
    pred,rec,key=map(indexed,["prediction_answers.tsv","recall_answers.tsv","key.tsv"])
    assert pred.keys()==rec.keys()==key.keys()
    totals=defaultdict(Counter)
    scored=[]
    pairs=defaultdict(dict)
    for sid,k in key.items():
        e,r,edit,n,replay=[int(k[f]) for f in ("event","route","edit","note_flip","replay")]
        w, note = e^edit, e^n
        bin_target=("L","R")[e^r]
        truth=("sun","moon")[e]
        user=(pred[sid]["bin"],rec[sid]["symbol"])
        assert user[0] in ("L","R","?") and user[1] in ("sun","moon","?")
        sources={"original":(e,e),"working_only":(w,w),"note_only":(note,note),"split":(w,note)}
        answers={s:(("L","R")[x^r],("sun","moon")[y]) for s,(x,y) in sources.items()}
        answers["session"]=user
        for method,(b,h) in answers.items():
            tally=totals[method]
            tally["bin_correct"]+=b==bin_target
            tally["recall_correct"]+=h==truth
            tally["both_correct"]+=b==bin_target and h==truth
            tally["unknown_responses"]+=(b=="?")+(h=="?")
            if edit and n and not replay:
                tally["both_correct_double_conflict_no_inline"]+=b==bin_target and h==truth
        pairs[e,r,n,replay][edit]=user
        scored.append((sid,bin_target,*user,truth,edit,n,replay))
    assert len(pairs)==16 and all(len(c)==2 for c in pairs.values())
    result=dict(episodes=len(key),matched_edit_pairs=len(pairs),
                bin_changes_across_edit=sum(c[0][0]!=c[1][0] for c in pairs.values()),
                recall_changes_across_edit=sum(c[0][1]!=c[1][1] for c in pairs.values()),
                double_conflict_no_inline=sum(int(k["edit"])+int(k["note_flip"])==2
                                              and k["replay"]=="0" for k in key.values()),methods=totals)
    write("scored.tsv",("id","true_bin","predicted_bin","recalled","true_symbol","edit","note_flip","replay"),scored)
    (DATA/"session_summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))


if __name__=="__main__":
    score()

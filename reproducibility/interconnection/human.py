"""Compare confidence distributions for the original experiment 6 pairings."""
from hashlib import sha256
from math import acos, degrees, sqrt

import numpy as np
import pandas as pd
from scipy.io import loadmat


HASHES = {
    "S": "42870fc56d056381042ee2f9f507aea1208ddfd8692bfea72b637d8b012f556c",
    "O": "86944f5a706f7402a43ca9065375a5a5fe90960b2672f685c7c993b665ffb3e8",
    "S-I": "aa73db628e571474d6adfce0372e1126275d36ad74ca5b6acdc7ba77ff7b4af1",
    "O-I": "411a2622bf186e4d1435b4cde1a5382c7bb8f860233adb1af7b1a95aac057f34",
}


def load_pairs(source, key):
    f = source / "Data" / f"exp6-{key}.mat"
    if sha256(f.read_bytes()).hexdigest() != HASHES[key]:
        raise ValueError(f"Unexpected source file for {key}")
    frame = pd.DataFrame(loadmat(f, simplify_cells=True)["data"])
    pairs = {}
    for pair, rows in frame.groupby("group", sort=True):
        a, b = [x.sort_values("trial").reset_index(drop=True) for _, x in rows.groupby("sbjID")]
        for person in (a, b):
            assert list(person.trial) == list(range(1, 161))
            assert np.all(person.sbjAcc == (person.sbjChoice == person.stimInterval))
        assert np.array_equal(a.otherChoice, b.sbjChoice) and np.array_equal(a.otherConfidence, b.sbjConfidence)
        if key in ("S","O"):
            assert np.array_equal(a.stimInterval,b.stimInterval) and np.array_equal(a.stimContrast,b.stimContrast)
        if key == "S":
            chosen = np.where(a.sbjConfidence>b.sbjConfidence, a.sbjChoice, b.sbjChoice)
            ties = a.sbjConfidence==b.sbjConfidence
            assert np.all(ties | (chosen==a.dyadChoice)) and np.all(a.dyadChoice==b.dyadChoice)
            assert np.all(a.dyadAcc == (a.dyadChoice==a.stimInterval))
        pairs[int(pair)] = (a,b)
    assert len(pairs)==12
    return pairs


def distribution(a,b):
    h = [np.bincount(x.sbjConfidence, minlength=7)[1:] for x in (a,b)]
    cos = sum(sqrt(int(x)*int(y)) for x,y in zip(*h))/len(a)
    return degrees(acos(min(1., cos))), abs(float(a.sbjConfidence.mean()-b.sbjConfidence.mean()))


def score(pair, baseline, start, stop, social):
    a,b = [v.iloc[start:stop] for v in pair]
    i,j = [v.iloc[start:stop] for v in baseline]
    angle,gap = distribution(a,b)
    isolated_angle,isolated_gap = distribution(i,j)
    expected = 0.
    for _,v in a.groupby(["stimInterval","stimContrast"]):
        pa = (v.sbjChoice==1).mean()
        pb = (v.otherChoice==1).mean()
        expected += len(v)*(pa*pb+(1-pa)*(1-pb))
    return dict(trials=len(a),angle_deg=angle,isolated_angle_deg=isolated_angle,angle_delta=angle-isolated_angle,
                gap_points=gap,isolated_gap_points=isolated_gap,gap_delta=gap-isolated_gap,
                agreement=float(np.mean(a.sbjChoice==b.sbjChoice)),conditional_expected=expected/len(a),
                individual_accuracy=float((a.sbjAcc.mean()+b.sbjAcc.mean())/2),
                team_accuracy=float(a.dyadAcc.mean()) if social else None)


def run(source):
    blocks,full=[],[]
    for name,key in (("social","S"),("observe","O")):
        pairs,isolated = load_pairs(source,key),load_pairs(source,key+"-I")
        for number, pair in pairs.items():
            ids = lambda frames: [int(x.sbjID.iloc[0]) for x in frames]
            assert ids(pair)==ids(isolated[number])
            base = dict(task=name,pair=number)
            full.append({**base,**score(pair,isolated[number],0,160,key=="S")})
            for block in range(4):
                blocks.append(dict(phase=3455+len(blocks),**base,block=block+1,
                                   **score(pair,isolated[number],40*block,40*(block+1),key=="S")))
    fields = ("angle_deg","isolated_angle_deg","angle_delta","gap_points","isolated_gap_points","gap_delta",
              "agreement","conditional_expected","individual_accuracy","team_accuracy")
    summary={}
    for name in ("social","observe"):
        rows=[r for r in full if r["task"]==name]
        summary[name]={k:sum(r[k] for r in rows)/len(rows) for k in fields if rows[0][k] is not None}
        summary[name]["narrower_angle_pairs"]=sum(r["angle_delta"]<-1e-12 for r in rows)
        summary[name]["smaller_gap_pairs"]=sum(r["gap_delta"]<-1e-12 for r in rows)
    return blocks,full,summary

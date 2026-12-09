"""Compare optimal code counts for the present with all future recorded readouts."""
from collections import defaultdict
from pathlib import Path
import sys
import tempfile

import numpy as np

from records import ROOT, save

sys.path.insert(0, str(ROOT/"reproducibility/ion_shape"))
sys.path.insert(0, str(ROOT/"reproducibility/nacl_contacts"))
from compress import decode
from inputs import frames


def sodium_tracks():
    tracks = defaultdict(list)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"trajectory"
        path.write_bytes(decode(ROOT/"results/ion_shape/trajectory.uad.xz"))
        for _, bounds, atoms in frames(path):
            box = bounds[:,1]-bounds[:,0]
            xyz = np.column_stack([atoms[k] for k in "xyz"])
            take = atoms["type"] == 90
            salt = xyz[atoms["type"] == 91]
            delta = salt[None,:,:]-xyz[take,None,:]
            delta -= box*np.rint(delta/box)
            contacts = np.any(np.sum(delta**2,axis=-1) <= 3.48**2, axis=1)
            for ion, active in zip(atoms["id"][take], contacts, strict=True):
                tracks[str(int(ion))].append(str(int(active)))
    assert len(tracks) == 20 and all(len(t) == 201 for t in tracks.values())
    return tracks


def exact_sequences(tracks, name):
    states, answers, successor, suffixes = [], [], [], []
    for track, seq in sorted(tracks.items()):
        for t, answer in enumerate(seq):
            states.append((track,t))
            answers.append(answer)
            successor.append(len(states) if t+1<len(seq) else -1)
            suffixes.append(tuple(seq[t:])+("END",))
    terminal = len(answers)
    successor = [terminal if s==-1 else s for s in successor]+[terminal]
    answers.append("END")
    states.append(("END",0))
    suffixes.append(("END",))
    def encode(values):
        ids = {}
        return [ids.setdefault(v,len(ids)) for v in values]
    codes = encode(answers)
    history = []
    limits = {}
    depth = 0
    while True:
        # Distinct observed signatures give both a necessary and sufficient code count.
        count = len(set(codes))
        history.append(dict(dataset=name,depth=depth,states=len(codes),minimum_codes=count))
        new = encode(zip(codes, (codes[s] for s in successor)))
        if len(set(new))==count:
            break
        if depth in (0,1,2,4,8,16,32):
            reps = {}
            for i,(old,next_code) in enumerate(zip(codes,new)):
                if old in reps and reps[old][1]!=next_code:
                    j = reps[old][0]
                    a,b = i,j
                    for k in range(depth+1):
                        assert answers[a]==answers[b]
                        a,b = successor[a],successor[b]
                    assert answers[a]!=answers[b]
                    limits[depth] = dict(dataset=name,agree_through=depth,first_difference=depth+1,
                                         track_a=states[i][0],index_a=states[i][1],track_b=states[j][0],
                                         index_b=states[j][1],answer_a=answers[a],answer_b=answers[b])
                    break
                reps[old] = (i,next_code)
        codes = new
        depth += 1
    # Independent computation of the all-horizons partition from explicit full suffixes.
    complete = encode(suffixes)
    assert codes == complete
    return history, list(limits.values())


def run(old, out):
    people = defaultdict(list)
    for r in old:
        if r["branch"]=="human":
            people[r["who"]].append((int(r["index"]),r["y"]))
    people = {p:[y for _,y in sorted(rows)] for p,rows in people.items()}
    traces, witnesses = [], []
    for name, seq in (("sodium_contact",sodium_tracks()),("human_next_archived_report",people)):
        h,w = exact_sequences(seq, name)
        traces += h
        witnesses += w
    save(out/"temporal_codes.tsv", traces)
    save(out/"first_disagreements.tsv", witnesses)

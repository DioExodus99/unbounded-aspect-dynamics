"""Recover ordered, aligned behavioral records and select physical-condition pairs."""
import csv
import hashlib
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase352_behavior_eeg_alignment import DEVELOPMENT, REPORT, behavior_blocks, match_block, read_eeg, verified_prefix
from perspective_mask import trials

PEOPLE = DEVELOPMENT[:20]
REGIONS = {"left": ("O1","PO3","PO7"), "right": ("O2","PO4","PO8"),
           "front": ("F3","Fz","F4"), "eyes": ("EOG1","EOG2")}


def word_records(root):
    d=trials(root)
    return d[d.task.isin(["a","c"])].dropna(subset=["pas"]).copy()


def gabor_records(root):
    manifest=Path(__file__).resolve().parents[1]/"phase352_sources.tsv"
    with manifest.open() as f:
        for row in csv.DictReader(f,delimiter="\t"):
            with (root/row["filename"]).open("rb") as source:
                if hashlib.file_digest(source,"sha256").hexdigest()!=row["sha256"]:
                    raise ValueError(row["filename"])
    records=[]
    for person in PEOPLE:
        eeg=read_eeg(root,person)
        signatures=[r[0] for r in eeg]
        prefix,sessions=verified_prefix(root,person,eeg)
        end=0
        for session in range(1,sessions+1):
            blocks=behavior_blocks(root/f"EEG_Decoding-{prefix}-{session}.txt")
            for block_id,(kind,block) in enumerate(blocks,1):
                if kind!="71":
                    continue
                match=match_block(block,eeg,signatures)
                if match is None or match[0]<end:
                    continue
                start=match[0]
                end=start+len(block)
                for j,row in enumerate(block):
                    _, code, ms=eeg[start+j]
                    if row["TaskError"]!="0" or code!=REPORT.get((row["TargetPresence"],row["Seen"])) or code not in (55,56,57,59):
                        continue
                    assert int(row["RespAwarTag"])==code
                    present=row["TargetPresence"]=="Present"
                    correct=None
                    if present:
                        response,reference=row["RespTilt.RESP"],row["RespTilt.CRESP"]
                        if not response or not reference:
                            raise ValueError("Missing tilt response on an eligible present trial")
                        correct=int(response==reference)
                        assert correct==int(row["RespTilt.ACC"])
                    records.append(dict(person=person,session=session,block=block_id,trial=j+1,
                                        ms=ms,present=present,seen=int(row["Seen"]),tilt=row["Tilt"],
                                        contrast=float(row["Contrast"]) if present else 0,correct=correct))
    return pd.DataFrame(records)


def matched_pairs(records):
    selected=[]
    for person in PEOPLE[:5]:
        d=records[(records.person==person)&records.present&(records.correct==1)]
        pairs=[]
        for _,group in d.groupby(["session","block","contrast","tilt"]):
            yes=group[group.seen==1].sort_values("trial")
            no=group[group.seen==0].sort_values("trial")
            for a,b in zip(yes.itertuples(),no.itertuples()):
                identity=f"{person}-{a.session}-{a.block}-{a.trial}-{b.trial}"
                key=hashlib.sha256(("UAD-glimpse-pair-v1-"+identity).encode()).hexdigest()
                pairs.append((key,int(a.ms),int(b.ms)))
        for rank,(key,a,b) in enumerate(sorted(pairs)[:20],1):
            selected.append((person,rank,a,b))
    return selected

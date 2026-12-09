"""Phase 17167. Inspect previously identified cluster reunions and pump contact interruptions."""
import argparse
import csv
import hashlib
import math
from pathlib import Path
import sys

import numpy as np
from inputs import HASHES, frames

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"reproducibility"/"ion_forecast"))
from forecast import release_track, workbook


def snapshot_sizes(labels,na,cl):
    return [int(np.count_nonzero(labels==labels[i])) for i in (na,cl)]


def cluster_reunions(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=HASHES["aggregates.txt"]:
        raise ValueError("Cluster source differs from the previous study")
    snapshot = {}
    for step,_,data in frames(path):
        idx = np.argsort(data["id"])
        ids = tuple(data["id"][idx].astype(int))
        if not snapshot:
            atom_ids = ids
        assert ids==atom_ids
        snapshot[step] = data["c_cc2"][idx].astype(int)
    episode_file = ROOT/"results/nacl_contacts/episodes.tsv"
    with episode_file.open() as stream:
        entries = [r for r in csv.DictReader(stream,delimiter="\t") if r["phase"]=="17165" and r["partition"]=="test"]
    out = []
    for entry in entries:
        start,na_id,cl_id = (int(entry[k]) for k in ("source_step","sodium","chloride"))
        na,cl = atom_ids.index(na_id),atom_ids.index(cl_id)
        window = [snapshot[start+i*1000] for i in range(11)]
        same = [s[na]==s[cl] for s in window]
        assert same[0]
        if not same[-1] or all(same):
            continue
        leave = same.index(False)
        again = same.index(True,leave+1)
        assert int(entry["first_exit_ps"])==leave
        sizes = snapshot_sizes(window[leave],na,cl)
        out.append(dict(na=na_id,cl=cl_id,source_step_at_entry=start,first_split_ps=leave,
                        first_reunion_ps=again,gap_ps=again-leave,cluster_size_before_split=snapshot_sizes(window[leave-1],na,cl)[0],
                        na_cluster_at_split=sizes[0],cl_cluster_at_split=sizes[1],
                        first_reunion_cluster_size=snapshot_sizes(window[again],na,cl)[0],
                        distinct_separate_spells=sum(a and not b for a,b in zip(same,same[1:]))))
    assert len(entries)==224 and len(out)==23
    return out


def local_reading(track,i):
    w,p = map(int,track[i,2:4])
    theta = math.degrees(math.atan2(math.sqrt(w+.5),math.sqrt(p+.5)))
    return w,p,round(theta,4)


def pump_spells(path):
    wb = workbook(path)
    out = []
    for run,sheet,c,e in ((5,"Fig.3",4,8),(35,"Fig.4",8,20)):
        track = release_track(wb[sheet],c,e)
        dry = np.flatnonzero(track[:,3]==0)
        for group in np.split(dry,np.flatnonzero(np.diff(dry)!=1)+1):
            if len(group)<3:
                continue
            start,end = map(int,group[[0,-1]])
            assert start>0 and track[start-1,3]>0
            after = end+1 if end+1<len(track) else None
            row = dict(run=run,first_zero_ns=start,zero_samples=len(group))
            for name,idx in (("before",start-1),("first_zero",start),("first_return",after)):
                w,p,angle = local_reading(track,idx) if idx is not None else ("","","")
                row.update({name+"_water":w,name+"_protein":p,name+"_angle_deg":angle})
            row["return_ns"] = after if after is not None else ""
            row["status"] = "contact_returned" if after is not None else "record_ended"
            out.append(row)
    assert [sum(r["run"]==k for r in out) for k in (5,35)]==[3,13]
    return out


def save(path,rows):
    with path.open("w",newline="") as output:
        w=csv.DictWriter(output,fieldnames=rows[0].keys(),delimiter="\t",lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("aggregates",type=Path)
    parser.add_argument("workbook",type=Path)
    parser.add_argument("out",type=Path)
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    save(args.out/"cluster_reunions.tsv",cluster_reunions(args.aggregates))
    save(args.out/"pump_contact_returns.tsv",pump_spells(args.workbook))

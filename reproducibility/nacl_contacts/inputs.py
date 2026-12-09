"""Read the two published periodic LAMMPS dumps, preserving timestamps and ion identities."""
from hashlib import sha256
from itertools import islice
import json

import numpy as np
from scipy.spatial import cKDTree

HASHES = {
    "in.lmp": "e1fb58ee9bf550070b2c3263caf57017371ccb84f1606777cab591fccf9644be",
    "meta.json": "ea157a05995af2b3cda0a41938ac46d4acfcdd35df1552fe96c05ccf6662ced0",
    "traj.lammpstrj": "9e1ef8933d4b10c81c9624e457cbc28ef331f91abd7c702d8c5fcd6e36201cab",
    "aggregates.txt": "6e376da27a81c85d1befc5e586cefb4912c0d4ad112f53f694062a29a0254fdd",
}


def frames(path):
    with path.open() as stream:
        for line in stream:
            assert line.strip() == "ITEM: TIMESTEP"
            step = int(next(stream))
            assert next(stream).strip() == "ITEM: NUMBER OF ATOMS"
            n = int(next(stream))
            assert next(stream).strip() == "ITEM: BOX BOUNDS pp pp pp"
            bounds = np.array([list(map(float,next(stream).split())) for _ in range(3)])
            header = next(stream).split()
            assert header[:2] == ["ITEM:", "ATOMS"]
            names = header[2:]
            data = np.loadtxt(list(islice(stream,n)))
            assert data.shape == (n,len(names))
            yield step,bounds,{k:data[:,i] for i,k in enumerate(names)}


def read(source):
    for name,digest in HASHES.items():
        if sha256((source/name).read_bytes()).hexdigest()!=digest:
            raise ValueError(f"Source checksum mismatch for {name}")
    meta = json.loads((source/"meta.json").read_text())
    types = [meta["cation_raw_type"],meta["anion_raw_type"]]
    ids = None
    distances, distance_steps, memberships, label_steps = [],[],[],[]
    comparisons = disagreements = 0
    for step,box,d in frames(source/"traj.lammpstrj"):
        selections = [np.flatnonzero(d["type"]==t) for t in types]
        selections = [s[np.argsort(d["id"][s])] for s in selections]
        this_ids = tuple(tuple(d["id"][s].astype(int)) for s in selections)
        if ids is None:
            ids = this_ids
        assert ids == this_ids and all(len(s)==20 for s in selections)
        coords = np.column_stack([d[k] for k in ("x","y","z")])
        length = box[:,1]-box[:,0]
        a,b = [(coords[s]-box[:,0])%length for s in selections]
        delta = a[:,None,:]-b[None,:,:]
        delta -= length*np.rint(delta/length)
        dist = np.linalg.norm(delta,axis=-1)
        tree_a,tree_b = (cKDTree(p,boxsize=length) for p in (a,b))
        for cutoff in (3.2,3.48,4.):
            near = tree_a.query_ball_tree(tree_b,cutoff)
            mask = np.zeros(dist.shape,dtype=bool)
            for i,js in enumerate(near):
                mask[i,js] = True
            comparisons += mask.size
            disagreements += int(np.count_nonzero(mask!=(dist<=cutoff)))
        distance_steps.append(step)
        distances.append(dist)
    for step,_,d in frames(source/"aggregates.txt"):
        labels = {}
        for atom_type,atom_id,label in zip(d["type"],d["id"],d["c_cc2"],strict=True):
            labels[int(atom_id)]=(int(atom_type),int(label))
        assert len(labels)==sum(map(len,ids))
        for t,group in zip(types,ids):
            assert all(labels[i][0]==t and labels[i][1]>0 for i in group)
        a,b = (np.array([labels[i][1] for i in group]) for group in ids)
        memberships.append(a[:,None]==b[None,:])
        label_steps.append(step)
    assert distance_steps==list(range(0,2000001,10000))
    assert label_steps==list(range(4000000,6000001,1000))
    assert disagreements==0
    audit = dict(coordinate_frames=len(distance_steps),aggregate_frames=len(label_steps),
                 overlapping_timestamps=len(set(distance_steps)&set(label_steps)),
                 sodium=len(ids[0]),chloride=len(ids[1]),temperature_K=meta["temperature"],
                 tested_pair_cutoff_frames=comparisons,independent_distance_disagreements=disagreements)
    return np.array(distances),np.array(memberships),ids,audit

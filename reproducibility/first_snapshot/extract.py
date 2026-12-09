"""Build tagged-water cases with origin-only predictors from pinned NavMs coordinates."""
import argparse
from collections import defaultdict
import hashlib
from pathlib import Path

from mdtraj.formats import XTCTrajectoryFile
import numpy as np
from scipy.spatial import cKDTree
from plan import ROOT, read, write

RADIUS = 0.32
HORIZONS = (1, 2, 4)


def image(vector, box):
    return vector - box*np.rint(vector/box)


def unit(vectors):
    return vectors / np.linalg.norm(vectors, axis=-1, keepdims=True)


def topology(path, species):
    lines = path.read_text().splitlines()
    atoms = [(line[5:10].strip(),line[10:15].strip()) for line in lines[2:-1]]
    assert len(atoms)==int(lines[1])
    def indices(pair):
        return np.array([i for i,a in enumerate(atoms) if a==pair], dtype=int)
    ions = indices((species.upper(),species.upper()))
    chlorides = indices(("CL","CL"))
    waters = indices(("SOL","OW"))
    assert all(atoms[i+1:i+3]==[("SOL","HW1"),("SOL","HW2")] for i in waters)
    first_lipid = next(i for i,(r,_) in enumerate(atoms) if r=="POPC")
    protein = np.array([i for i,(_,a) in enumerate(atoms[:first_lipid]) if not a.lstrip("0123456789").startswith("H")])
    return ions, chlorides, waters, protein


def regions(water, centers, axes, box, tree, exhaustive):
    if exhaustive:
        neighbors = [np.where(np.linalg.norm((water-c+box/2)%box-box/2,axis=1)<=RADIUS)[0] for c in centers]
    else:
        neighbors = tree.query_ball_point(centers%box, RADIUS+1e-10)
    groups = []
    for center,axis,ix in zip(centers,axes,neighbors):
        ids = np.sort(np.asarray(ix,dtype=int))
        offset = image(water[ids]-center,box)
        dist = np.linalg.norm(offset,axis=1)
        ids,offset,dist = ids[dist<=RADIUS],offset[dist<=RADIUS],dist[dist<=RADIUS]
        cosine = (offset@axis)/dist
        groups.append({"shell":ids,"cone":ids[cosine>=.5]})
    return groups


def cases(xyz, boxes, topology_ids, anchor, exhaustive=False):
    ions,chlorides,waters,protein = topology_ids
    origin = xyz[0]
    b = boxes[0]
    delta = image(origin[chlorides][None,:,:]-origin[ions][:,None,:],b)
    length = np.linalg.norm(delta, axis=2)
    nearest = np.argmin(length,axis=1)
    d = length[np.arange(len(ions)),nearest]
    valid = d>.348
    cats = ions[valid]
    axes = unit(delta[np.arange(len(ions)),nearest][valid])
    distances = d[valid]
    near_protein = cKDTree(origin[protein]%b,boxsize=b).query(origin[cats]%b)[0]
    tree0 = cKDTree(origin[waters]%b,boxsize=b)
    start = regions(origin[waters],origin[cats],axes,b,tree0,exhaustive)
    # These future sets are labels only. Neither staging nor computation of a feature uses them.
    future = []
    for step in HORIZONS:
        w = xyz[step,waters]
        box = boxes[step]
        tree = None if exhaustive else cKDTree(w%box,boxsize=box)
        future.append(regions(w,xyz[step,cats],axes,box,tree,exhaustive))
    for i,cat in enumerate(cats):
        for region,members in start[i].items():
            if not len(members):
                continue
            atoms = waters[members]
            offset = image(origin[atoms]-origin[cat],b)
            radius = np.linalg.norm(offset,axis=1)
            radial = unit(offset)
            h1 = unit(image(origin[atoms+1]-origin[atoms],b))
            h2 = unit(image(origin[atoms+2]-origin[atoms],b))
            radial_cos = lambda x: np.sum(x*radial,axis=1)
            outside = radius>np.median(radius)
            facing = radial@axes[i]>=.75
            dipole = radial_cos(unit(h1+h2))>=.60
            if exhaustive:
                nearest_water = []
                for member in members:
                    sep=np.linalg.norm((origin[waters]-origin[waters[member]]+b/2)%b-b/2,axis=1)
                    sep[member]=np.inf
                    nearest_water.append(sep.min())
                near = np.asarray(nearest_water)<=.285
            else:
                near = tree0.query(origin[atoms]%b,k=2)[0][:,1]<=.285
            tilt = np.abs(radial_cos(h1)-radial_cos(h2))>=.40
            bits = sum(a.astype(int)<<j for j,a in enumerate((outside,facing,dipole,near,tilt)))
            ctx = sum(int(v)<<j for j,v in enumerate((distances[i]<=.55,near_protein[i]<=.60,
                       radius.mean()>.26,np.linalg.norm(radial.mean(axis=0))>.50)))
            exits = np.zeros(len(atoms),int)
            turns = exits.copy()
            for j, later in enumerate(future):
                endpoint = later[i][region]
                absent = ~np.isin(members,endpoint)
                new_water = np.any(~np.isin(endpoint,members))
                exits |= absent.astype(int)<<j
                turns |= (absent & new_water).astype(int)<<j
            for atom,features,ex,turn in zip(atoms,bits,exits,turns):
                yield dict(anchor=anchor,ion=int(cat)+1,chloride=int(chlorides[nearest[valid][i]])+1,
                           region=region,water=int(atom)+1,count=len(members),contexts=ctx,
                           features=int(features),exit_bits=int(ex),turnover_bits=int(turn))


def extract(source, destination, audit):
    hashes={r["file"]:r["sha256"] for r in read(ROOT/"results/channel_exit/inputs/source_hashes.tsv")}
    destination.mkdir(exist_ok=True,parents=True)
    for species in ("Na","K"):
        gro,xtc=(source/(species+"."+ext) for ext in ("gro","xtc"))
        for path in (gro,xtc):
            with path.open("rb") as handle:
                assert hashlib.file_digest(handle,"sha256").hexdigest()==hashes[path.name]
        topo=topology(gro,species)
        with XTCTrajectoryFile(str(xtc),"r") as trj:
            for block in range(4):
                shard=destination/f"{species}_{block}.tsv.gz"
                expected=defaultdict(list)
                if audit:
                    for row in read(shard):
                        expected[int(row["anchor"])].append(row)
                records=[]
                for anchor in range(block*16,(block+1)*16):
                    if audit and anchor%8!=0:
                        continue
                    trj.seek(16*anchor)
                    xyz,time,_,box=trj.read(5)
                    boxes=box.diagonal(axis1=1,axis2=2).astype(float)
                    assert len(time)==5 and np.allclose(np.diff(time),50,rtol=0,atol=.001)
                    assert np.allclose(box,[np.diag(b) for b in boxes]) and (boxes>1).all()
                    rows=list(cases(xyz.astype(float),boxes,topo,anchor,exhaustive=audit))
                    if audit:
                        assert [{k:str(v) for k,v in r.items()} for r in rows]==expected[anchor]
                        # Holding the future at the origin must erase outcomes and preserve all predictors.
                        frozen = list(cases(np.repeat(xyz[:1].astype(float),5,axis=0),
                                            np.repeat(boxes[:1],5,axis=0),topo,anchor))
                        assert len(frozen)==len(rows)
                        for real,control in zip(rows,frozen,strict=True):
                            assert control==dict(real,exit_bits=0,turnover_bits=0)
                    else:
                        records.extend(rows)
                if not audit:
                    write(shard,records)
                print(species,block,"audited" if audit else len(records),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--audit",action="store_true")
    args=p.parse_args()
    extract(args.source,args.output,args.audit)

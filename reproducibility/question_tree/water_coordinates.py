"""Extract identity-preserving directional hydration counts, or verify them by exhaustive distance scans."""
import argparse
import hashlib
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from mdtraj.formats import XTCTrajectoryFile
from plan import ROOT,packed,read,table

KEYS=("species","pair","frame","ion","chloride","old_shell","new_shell","shared_shell",
      "old_cone","new_cone","shared_cone","replacement")
RAD=.32


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def image(x,box):
    return x-box*np.rint(x/box)


def selections(positions,species):
    return [np.array([i for i,r in enumerate(positions) if (r[5:10].strip(),r[10:15].strip())==match],int)
            for match in ((species.upper(),species.upper()),("CL","CL"),("SOL","OW"))]


def shells(ox,cats,dirs,box,direct):
    if not direct:
        points=np.mod(ox,box)
        tree=cKDTree(points,boxsize=box)
        lists=tree.query_ball_point(np.mod(cats,box),r=RAD+1e-10)
    res=[]
    for i,(cat,axis) in enumerate(zip(cats,dirs)):
        idx=np.arange(len(ox)) if direct else np.asarray(lists[i],int)
        if direct:
            delta=(ox[idx]-cat+box/2)%box-box/2
            radius=np.linalg.norm(delta,axis=1)
            mask=radius<=RAD
            indices=idx[mask]
            unit=delta[mask]/radius[mask,None]
            cone=indices[(unit@(axis/np.linalg.norm(axis)))>=.5]
        else:
            delta=image(ox[idx]-cat,box)
            r2=np.einsum("ij,ij->i",delta,delta)
            indices=idx[r2<=RAD**2]
            projection=delta[r2<=RAD**2]@axis
            cone=indices[projection>=.5*np.sqrt(r2[r2<=RAD**2]*(axis@axis))]
        res.append((set(indices),set(cone)))
    return res


def extract(source,direct):
    hashes={r["file"]:r["sha256"] for r in read(ROOT/"results/channel_exit/inputs/source_hashes.tsv")}
    rows=[]
    for species in ("Na","K"):
        gro,xtc=[source/f"{species}.{ext}" for ext in ("gro","xtc")]
        for f in (gro,xtc):
            assert digest(f)==hashes[f.name]
        lines=gro.read_text().splitlines()
        assert int(lines[1])==len(lines)-3
        cat,cl,ow=selections(lines[2:-1],species)
        assert len(cat) and len(cl) and len(ow)
        indices=np.concatenate([cat,cl,ow])
        with XTCTrajectoryFile(str(xtc),"r") as handle:
            for pair,t in enumerate(range(8,1024,16)):
                handle.seek(t-1)
                xyz,clock,_,box=handle.read(2,atom_indices=indices)
                assert len(xyz)==2 and abs(float(clock[1]-clock[0])-50)<.001
                assert np.allclose(box,np.array([np.diag(np.diag(b)) for b in box]),atol=1e-7)
                frames=np.split(xyz.astype(float),[len(cat),len(cat)+len(cl)],axis=1)
                ions,chlorides,waters=frames
                lens=[np.diag(v).astype(float) for v in box]
                dx=image(chlorides[1][None,:,:]-ions[1][:,None,:],lens[1])
                if direct:
                    d2=np.linalg.norm(dx,axis=2)
                    near=np.argmin(d2,axis=1)
                    valid=np.min(d2,axis=1)>.348
                else:
                    d2=np.einsum("ijk,ijk->ij",dx,dx)
                    near=d2.argmin(1)
                    valid=d2.min(1)>.348**2
                snapshots=[]
                for k in (0,1):
                    direction=image(chlorides[k,near[valid]]-ions[k,valid],lens[k])
                    snapshots.append(shells(waters[k],ions[k,valid],direction,lens[k],direct))
                for idx,((s,a),(u,b)) in zip(np.flatnonzero(valid),zip(*snapshots)):
                    row=(species,pair,t,int(cat[idx])+1,int(cl[near[idx]])+1,len(s),len(u),len(s&u),
                         len(a),len(b),len(a&b),min(len(a-b),len(b-a)))
                    rows.append(dict(zip(KEYS,row)))
    return rows


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("ledger",type=Path)
    parser.add_argument("--verify-direct",action="store_true")
    args=parser.parse_args()
    data=table(extract(args.source,args.verify_direct),KEYS)
    if args.verify_direct:
        import gzip
        assert gzip.decompress(args.ledger.read_bytes())==data
        print("Independent exhaustive distance and identity checks reproduced every water record.")
    else:
        args.ledger.parent.mkdir(parents=True,exist_ok=True)
        packed(args.ledger,data)
        print("Paired water records:",data.count(b"\n")-1)

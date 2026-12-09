"""Make ion-centered readings and identity-preserving visits from explicit-water NavMs coordinates."""
import argparse
import csv
import gzip
import hashlib
import io
from itertools import combinations, groupby
from pathlib import Path

import numpy as np
from mdtraj.formats import XTCTrajectoryFile

from acquire import FRAMES, SPECIES


def image(x, box):
    return x - box*np.rint(x/box)


def atom_groups(gro,species):
    lines=gro.read_text().splitlines()
    atoms=[(int(s[:5]),s[5:10].strip(),s[10:15].strip()) for s in lines[2:-1]]
    assert len(atoms)==int(lines[1])
    first_lipid=next(i for i,(_,r,_) in enumerate(atoms) if r=="POPC")
    oxygen=np.array([i for i,(_,_,n) in enumerate(atoms[:first_lipid]) if n.startswith("O")],int)
    water=np.array([i for i,(_,r,n) in enumerate(atoms) if (r,n)==("SOL","OW")],int)
    ions=np.array([i for i,(_,r,n) in enumerate(atoms) if (r,n)==(species.upper(),species.upper())],int)
    ring=np.array([i for i,(k,r,n) in enumerate(atoms[:first_lipid]) if (k,r,n)==(178,"GLU","CA")],int)
    assert len(ring)==4 and len(ions)>0 and len(water)>0 and len(oxygen)>0
    return ring,ions,oxygen,water


def write(path,rows):
    def output(handle):
        writer=csv.writer(handle,delimiter="\t",lineterminator="\n")
        writer.writerows(rows)
    if path.suffix==".gz":
        with path.open("wb") as raw, gzip.GzipFile(fileobj=raw,filename="",mode="wb",mtime=0) as zipped:
            with io.TextIOWrapper(zipped,encoding="utf-8",newline="") as handle:output(handle)
    else:
        with path.open("w",newline="") as handle:output(handle)


def local_cloud(coords,center,box):
    # Any oxygen within 0.32 nm of an at-risk ion must be within this cube.
    shifted=image(coords-center,box)
    return shifted[np.max(np.abs(shifted),axis=1)<=1.33]


def counts(cloud,ion):
    squared=np.sum((cloud-ion)**2,axis=1)
    return int(np.sum(squared<=0.32**2)),int(np.sum(squared<=0.25**2))


def extract_species(source,species):
    ring,ions,protein,water=atom_groups(source/(species+".gro"),species)
    ordered=np.concatenate((ring,ions,protein,water))
    cuts=np.cumsum([len(ring),len(ions),len(protein)])
    radius=np.empty((FRAMES,len(ions)));height=radius.copy()
    times=[];readings=[]
    with XTCTrajectoryFile(str(source/(species+".xtc")),"r") as handle:
        for start in range(0,FRAMES,8):
            xyz,clock,_,boxes=handle.read(8,atom_indices=ordered)
            if len(xyz)!=8:raise ValueError("Truncated XTC prefix")
            for j,(coords,box) in enumerate(zip(xyz,boxes)):
                t=start+j;diag=box.diagonal().astype(float)
                if not np.allclose(box,np.diag(diag)) or np.any(diag<4):raise ValueError("Unsupported box")
                ring_xyz,ion_xyz,p_xyz,w_xyz=np.split(coords.astype(float),cuts)
                ring_xyz=ring_xyz[0]+image(ring_xyz-ring_xyz[0],diag)
                center=ring_xyz.mean(axis=0);landmarks=ring_xyz-center
                mid=image(ion_xyz-center,diag)
                radius[t]=np.linalg.norm(mid,axis=1);height[t]=mid[:,2]
                candidates=np.flatnonzero(radius[t]<=1.)
                row={}
                if len(candidates):
                    wp=local_cloud(w_xyz,center,diag);pp=local_cloud(p_xyz,center,diag)
                    for c in candidates:
                        w32,w25=counts(wp,mid[c]);p32,p25=counts(pp,mid[c])
                        sides=np.linalg.norm(landmarks-mid[c],axis=1)
                        widths=[(sides[a]+sides[b]+np.linalg.norm(landmarks[a]-landmarks[b]))/2
                                for a,b in combinations(range(4),2)]
                        row[c]=(w32,p32,w25,p25,float(np.mean(widths)))
                readings.append(row)
            times.extend(clock.tolist())
    if not np.allclose(np.diff(times),50,rtol=0,atol=.001):raise ValueError("Unexpected time grid")
    inside=radius<=1.
    visits=[]
    for c,atom in enumerate(ions):
        cursor=0
        for flag,values in groupby(inside[:,c]):
            length=sum(1 for _ in values)
            if flag:
                last=cursor+length-1
                confirm=last+2 if last+2<FRAMES and not inside[last+2,c] else ""
                visits.append((species,int(atom)+1,cursor,last,length,confirm,int(cursor==0),int(last==FRAMES-1)))
            cursor+=length
    records=[]
    for t,row in enumerate(readings):
        for c,(w32,p32,w25,p25,b) in row.items():
            outside=~inside[t+1:t+41,c]
            confirmations=np.flatnonzero(outside[1:] & outside[:-1])
            delay=int(confirmations[0]+2) if len(confirmations) else 0
            dr=radius[t,c]-radius[t-4,c] if t>=4 else None
            dz=height[t,c]-height[t-4,c] if t>=4 else None
            records.append((species,t,f"{times[t]/1000:.4f}",int(ions[c])+1,
                            f"{radius[t,c]:.9f}",f"{height[t,c]:.9f}",
                            "" if dr is None else f"{dr:.9f}","" if dz is None else f"{dz:.9f}",
                            w32,p32,w25,p25,f"{b:.9f}",delay,min(40,FRAMES-1-t)))
    return records,visits


def main(source,out):
    out.mkdir(parents=True,exist_ok=True)
    rows=[("species","frame","source_ns","atom_1based","r_nm","z_nm","dr4_nm","dz4_nm",
           "W32","P32","W25","P25","width_nm","exit_confirmation_delay","available_future_frames")]
    visits=[("species","atom_1based","first_inside","last_inside","inside_frames","exit_confirmed_at",
             "begins_in_first_frame","ends_in_last_frame")]
    checks=[("file","sha256")]
    for species in SPECIES:
        for ext in ("gro","xtc"):
            path=source/f"{species}.{ext}"
            with path.open("rb") as f: digest=hashlib.file_digest(f,"sha256").hexdigest()
            checks.append((path.name,digest))
        data,spells=extract_species(source,species); rows.extend(data);visits.extend(spells)
        print(species,"inside ion-frames:",len(data),"visits:",len(spells),flush=True)
    write(out/"readings.tsv.gz",rows);write(out/"visits.tsv",visits);write(out/"source_hashes.tsv",checks)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();main(a.source,a.out)

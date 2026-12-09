"""Apply two frozen sodium models to 50-ps tagged-water outcomes in a different trajectory."""
import argparse
from collections import defaultdict
import hashlib
from pathlib import Path
import sys

import numpy as np
from scipy.spatial import cKDTree
from plan import HERE, OUT, write
from scoring import fit, load, variables

sys.path.append(str(HERE.parent/"nacl_contacts"))
from inputs import HASHES, frames


def geometries(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=HASHES["traj.lammpstrj"]:
        raise ValueError("Unexpected bulk-salt trajectory")
    snapshots=[]
    for index,(step,bounds,atoms) in enumerate(frames(path)):
        assert step==10000*index
        order=np.argsort(atoms["id"])
        species=atoms["type"][order]
        ids=atoms["id"][order]
        if index==0:
            first_ids,first_species=ids,species
        assert np.array_equal(ids,first_ids) and np.array_equal(species,first_species)
        xyz=(np.column_stack([atoms[k] for k in "xyz"])[order]-bounds[:,0])/10
        box=(bounds[:,1]-bounds[:,0])/10
        snapshots.append((box,xyz[species==90],xyz[species==91],xyz[species==2]))
    assert len(snapshots)==201
    return snapshots, first_ids[first_species==90].astype(int), first_ids[first_species==2].astype(int)


def delta(v,b):
    return (v+b/2)%b-b/2


def observations(snapshots, ion_ids, water_ids):
    rows=defaultdict(list)
    anchors=list(range(0,len(snapshots)-5,8))
    windows={int(t):i+1 for i,w in enumerate(np.array_split(anchors,4)) for t in w}
    for t in anchors:
        b,ions,cl,waters=snapshots[t]
        eb,ei,_,ew=snapshots[t+5]
        tree=cKDTree(waters%b,boxsize=b)
        for ion,center in enumerate(ions):
            cd=delta(cl-center,b)
            dist=np.linalg.norm(cd,axis=1)
            j=dist.argmin()
            if dist[j]<=.348:
                continue
            axis=cd[j]/dist[j]
            start=delta(waters-center,b)
            end=delta(ew-ei[ion],eb)
            r=np.linalg.norm(start,axis=1)
            er=np.linalg.norm(end,axis=1)
            for region in ("cone","shell"):
                member=r<=.32
                target=er<=.32
                if region=="cone":
                    member &= start@axis>=.5*r
                    target &= end@axis>=.5*er
                n=int(member.sum())
                if n==0:
                    continue
                end_new=np.any(target & ~member)
                y=((~target[member]) & end_new).astype(int)
                f=(r[member]>np.median(r[member]) if region=="cone" else
                   tree.query(waters[member]%b,k=2)[0][:,1]<=.285)
                rows[region].append((windows[t],n,f.astype(int),y,t,int(ion_ids[ion]),water_ids[member]))
    return rows


def score(source,inputs,output):
    panels=load(inputs)
    records=observations(*geometries(source))
    tagged=[]; diagnostics=[]
    scores=[]
    for region,clue in (("cone","outer"),("shell","neighbor")):
        panel=panels["Na",region]
        spec=dict(feature=clue,context="count",horizon_ps=50,target="turnover")
        x,feat,truth=variables(panel,spec)
        b,m,s=fit(x,feat,truth,panel.anchor<32)
        independent=[]
        for w,n,f,y,t,ion,ids in records[region]:
            for bit,event,atom in zip(f,y,ids):
                independent.append((2*min(8,n),bit,event))
                tagged.append(dict(region=region,window=w,origin_frame=t,ion=ion,water=int(atom),
                                   start_count=n,clue_on=int(bit),turnover=int(event)))
        outside=np.asarray(independent).T
        for src,xx,ff,yy in (("NavMs fit",x[panel.anchor<32],feat[panel.anchor<32],truth[panel.anchor<32]),
                              ("NavMs test",x[panel.anchor>=32],feat[panel.anchor>=32],truth[panel.anchor>=32]),
                              ("Toyota test",*outside)):
            for key in np.unique(xx):
                for bit in (0,1):
                    sub=(xx==key)&(ff==bit)
                    diagnostics.append(dict(source=src,region=region,clue=clue,capped_occupancy=int(key)//2,
                                            clue_on=bit,water_cases=int(sub.sum()),events=int(yy[sub].sum()),
                                            empirical_rate=float(yy[sub].mean()) if sub.any() else "",
                                            frozen_reference=float(b[key]),frozen_ordinary=float(m[key,bit])))
        for window in ("all",1,2,3,4):
            total=events=0
            losses=np.zeros(3)
            ranks=[]
            for w,n,f,y,*_ in records[region]:
                if window!="all" and w!=window:
                    continue
                pos=int(y.sum())
                total+=n;events+=pos
                x=2*min(n,8)
                p=m[x,f]
                losses+=np.array([np.sum((pred-y)**2) for pred in (b[x],p,s[x,f])])
                if 0<pos<n:
                    diff=p[y==1,None]-p[y==0][None,:]
                    ranks.append(np.mean((diff>0)+.5*(diff==0)))
            base,ordinary,sphere=losses/total
            rank=float(np.mean(ranks)) if ranks else None
            support=total>=50 and min(events,total-events)>=8
            def decision(value,adequate):
                return "insufficient" if not adequate else "pass" if value>1e-12 else "fail"
            scores.append(dict(region=region,clue=clue,window=window,waters=total,events=events,mixed_groups=len(ranks),
                               base_brier=base,ordinary_brier=ordinary,sphere_brier=sphere,brier_gain=base-ordinary,
                               concordance=rank if rank is not None else "",brier_status=decision(base-ordinary,support),
                               rank_status=decision((rank or 0)-.5,support and len(ranks)>=8)))
    output.mkdir(exist_ok=True,parents=True)
    write(output/"toyota.tsv",scores)
    write(output/"tagged_cases.tsv.gz",tagged)
    write(output/"calibration_by_occupancy.tsv",diagnostics)
    for r in scores:
        print(r["region"],r["window"],r["waters"],r["mixed_groups"],r["brier_gain"],r["concordance"],r["brier_status"],r["rank_status"])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("--inputs",type=Path,default=OUT/"inputs")
    p.add_argument("--output",type=Path,default=OUT/"transfer")
    arg=p.parse_args();score(arg.source,arg.inputs,arg.output)

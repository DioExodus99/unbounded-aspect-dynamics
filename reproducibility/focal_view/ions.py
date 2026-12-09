"""Ion-centered coordinates, candidate identities, and temporal contact forecasts."""
from collections import defaultdict
import hashlib
from pathlib import Path
import sys
import numpy as np

from common import probability,select

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"nacl_contacts"))
from inputs import frames,HASHES

BASE=["contacts","mean_nearest","change_contacts"]
PAIR=BASE+["distance","change_distance"]
WIDE=PAIR+["gap","prior_nearest","competitors"]
NOW=["contacts","mean_nearest","distance","gap","competitors","angle"]
MOTION=NOW+["change_distance"]
HISTORY=MOTION+["prior_nearest","prior_contacts"]
MODELS={"box":BASE,"pair":PAIR,"wide_ordinary":WIDE+["cosine"],"wide_sphere":WIDE+["angle"],
        "present_only":NOW,"motion":MOTION,"history":HISTORY}
CUTOFF=3.48


def relative(a,b,box):
    d=b[None,:,:]-a[:,None,:]
    return d-box*np.rint(d/box)


def geometry(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=HASHES["traj.lammpstrj"]:
        raise ValueError("Unexpected coordinate file")
    directions=[]
    first_ids=None
    errors=[]
    angle_errors=[]
    R=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]])
    for t,(step,bounds,items) in enumerate(frames(path)):
        assert step==10000*t
        box=bounds[:,1]-bounds[:,0]
        pos=np.column_stack([items[k] for k in ("x","y","z")])-bounds[:,0]
        idx=[np.flatnonzero(items["type"]==kind) for kind in (90,91)]
        idx=[s[np.argsort(items["id"][s])] for s in idx]
        ids=tuple(tuple(map(int,items["id"][s])) for s in idx)
        if first_ids is None:
            first_ids=ids
        assert ids==first_ids
        a,b=(pos[s] for s in idx)
        d=relative(a,b,box)
        shift=np.array([5.4,-2.3,7.1])
        d2=relative((a+shift)%box,(b+shift)%box,box)
        # At exactly half a box two opposite image directions are equally close.
        # Compare distances for all pairs, displacements and angles for the used directions.
        norm=np.linalg.norm(d,axis=2)
        dv=np.linalg.norm(d2,axis=2)
        order=np.argsort(norm,axis=1,kind="stable")[:,:2]
        ar=np.arange(len(a))[:,None]
        u=d[ar,order]/norm[ar,order,None]
        v=d2[ar,order]/dv[ar,order,None]
        ang=lambda x:np.arccos(np.clip((x[:,0]*x[:,1]).sum(axis=1),-1,1))
        errors.append(np.max(abs(norm-dv)))
        angle_errors.append(max(np.max(abs(ang(u)-ang(v))),np.max(abs(ang(u)-ang(u@R)))))
        directions.append(d)
    assert len(directions)==201 and max(errors)<1e-10 and max(angle_errors)<1e-10
    return np.array(directions),first_ids,dict(frames=len(directions),max_distance_error_A=max(errors),
                                             max_angle_error_rad=max(angle_errors))


def raw(path):
    d,ids,audit=geometry(path)
    distance=np.linalg.norm(d,axis=-1)
    ranked=np.argsort(distance,axis=2,kind="stable")
    near=ranked[:,:,0]
    ncontact=(distance<=CUTOFF).sum(axis=(1,2))
    means=distance.min(axis=2).mean(axis=1)
    result={"train":[],"test":[]}
    for part,(lo,hi) in {"train":(0,119),"test":(121,200)}.items():
        for t in range(lo+3,hi-1):
            for i,na in enumerate(ids[0]):
                j,k=ranked[t,i,:2]
                dist=distance[t,i,j]
                if dist<=CUTOFF:
                    continue
                gap=distance[t,i,k]-dist
                cosine=np.clip(d[t,i,j]@d[t,i,k]/(dist*distance[t,i,k]),-1,1)
                angle=np.arccos(cosine)/np.pi
                b=gap/CUTOFF
                norm=1+angle**2+b*b
                xyz=(2*angle/norm,2*b/norm,1-2/norm)
                decoded=xyz[0]/(1-xyz[2])
                assert np.allclose([decoded,xyz[1]/(1-xyz[2])],[angle,b],rtol=0,atol=1e-10)
                result[part].append(dict(who=na,index=t,chloride=ids[1][j],contacts=int(ncontact[t]),
                    mean_nearest=means[t],change_contacts=int(ncontact[t]-ncontact[t-3]),distance=dist,
                    change_distance=dist-distance[t-1,i,j],gap=gap,prior_nearest=int(np.sum(near[t-3:t,i]==j)),
                    prior_contacts=int(np.sum(distance[t-3:t,i,j]<=CUTOFF)),
                    competitors=int(np.count_nonzero(distance[t,:,j]<=5.5)-(dist<=5.5)),
                    cosine=cosine,angle=decoded,dne_x=xyz[0],dne_y=xyz[1],dne_z=xyz[2],
                    any_contact=int(np.any(distance[t+1:t+3,i]<=CUTOFF)),y=int(np.any(distance[t+1:t+3,i,j]<=CUTOFF))))
    return result,audit


def donors(rows,stratify):
    groups=defaultdict(list)
    for r in rows:
        band=int(np.searchsorted([4.5,6],r["distance"],side="right")) if stratify else 0
        groups[r["index"],band].append(r)
    out={}
    for rs in groups.values():
        rs.sort(key=lambda r:r["who"])
        for i,r in enumerate(rs):
            out[r["index"],r["who"]]=rs[(i+1)%len(rs)] if len(rs)>1 else None
    return out


def analyse(path):
    data,audit=raw(path)
    train,test=data["train"],data["test"]
    Y=[r["y"] for r in train]
    def matrix(rows,features):
        return np.array([[r[k] for k in features] for r in rows])
    for k,cols in MODELS.items():
        pred=probability(matrix(train,cols),Y,matrix(test,cols))
        for r,p in zip(test,pred,strict=True):
            r[k]=p
    for r in test:
        r["frequency"]=(sum(Y)+.5)/(len(Y)+1)
    broad=donors(test,False)
    narrow=donors(test,True)
    altered=[]
    eligible=[]
    for r in test:
        key=(r["index"],r["who"])
        source=broad[key]
        r["wrong_ion"]=source["wide_sphere"] if source else None
        r["donor_ion"]=source["who"] if source else None
        donor=narrow[key]
        r["donor_history_ion"]=donor["who"] if donor else None
        r["wrong_history"]=None
        if donor:
            eligible.append(r)
            altered.append(dict(r,prior_nearest=donor["prior_nearest"],prior_contacts=donor["prior_contacts"]))
    probs=probability(matrix(train,HISTORY),Y,matrix(altered,HISTORY))
    for r,p in zip(eligible,probs,strict=True):
        r["wrong_history"]=p
    audit.update(train_eligible=len(train),test_eligible=len(test),train_positive=sum(Y))
    return select(test,"ion"),test,audit

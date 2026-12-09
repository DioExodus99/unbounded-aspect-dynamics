"""Read all released positions and extract origin-only geometry and identity-resolved labels."""
import json
from mdtraj.formats import XTCTrajectoryFile
import numpy as np
from scipy.spatial import cKDTree
from design import HORIZONS, OUT, SEEDS, write


def trajectory(seed):
    src = OUT/"trajectories"/str(seed)
    meta = json.loads((src/"setup.json").read_text())
    arrays = []
    for low in range(0,401,25):
        with XTCTrajectoryFile(str(src/f"frame_{low:03d}.xtc")) as tr:
            xyz,time,step,box = tr.read()
        frame = np.arange(low,min(low+25,401))
        assert np.array_equal(time,frame/4) and np.array_equal(step,frame*125)
        assert np.all(box==2*np.eye(3)) and np.isfinite(xyz).all()
        arrays.append(xyz)
    indices = {k:np.array(v) for k,v in meta["elements"].items()}
    return np.concatenate(arrays).astype(float), indices


def image(v):
    return v-2*np.rint(v/2)


def lengths(v):
    return np.linalg.norm(v,axis=-1)


def unit(v):
    return v/lengths(v)[...,None]


def cases(seed):
    xyz,idx = trajectory(seed)
    oxygen = idx["O"]
    waters = xyz[:,oxygen]
    h1,h2 = [unit(image(xyz[:,oxygen+i]-waters)) for i in (1,2)]
    neighbor = {}
    for frame in range(0,400,4):
        w = waters[frame]%2
        neighbor[frame] = cKDTree(w,boxsize=2).query(w,k=2)[0][:,1]<=.285
    for ion in idx["Na"]:
        offsets = image(waters-xyz[:,ion,None])
        dist = lengths(offsets)
        shell = dist<=.32
        for frame in range(0,400,4):
            cl = image(xyz[frame,idx["Cl"]]-xyz[frame,ion])
            cd = lengths(cl)
            near = cd.argmin()
            if cd[near]<=.348:
                continue
            axis = cl[near]/cd[near]
            end = min(frame+201,401)
            section = slice(frame,end)
            for region in ("shell","cone"):
                inside = shell[section]
                if region=="cone":
                    inside = inside & (offsets[section]@axis>=.5*dist[section])
                start = inside[0]
                members = np.flatnonzero(start)
                if not len(members):
                    continue
                radial = unit(offsets[frame,members])
                r = dist[frame,members]
                a,b = h1[frame,members],h2[frame,members]
                dot = lambda v: np.sum(v*radial,axis=1)
                flags = (r>np.median(r),radial@axis>=.75,dot(unit(a+b))>=.60,
                         neighbor[frame][members],np.abs(dot(a)-dot(b))>=.40)
                features = sum(v.astype(int)<<i for i,v in enumerate(flags))
                inside_old = inside[:,members]
                new = inside[:,~start].any(axis=1)
                outcomes = np.zeros((5,len(members)),int)
                for j,h in enumerate(HORIZONS):
                    k = 4*h
                    if k>=len(inside):
                        continue
                    absent = ~inside_old[k]
                    past = ~inside_old[1:k]
                    returned = (~absent) & past.any(axis=0)
                    turnover_return = (~absent) & (past & new[1:k,None]).any(axis=0)
                    coarse = (~absent) & (~inside_old[40:k:40]).any(axis=0)
                    outcomes |= np.asarray([absent,absent & new[k],returned,turnover_return,coarse],int)<<j
                for i,water in enumerate(oxygen[members]):
                    yield dict(seed=seed,origin_ps=frame//4,ion=int(ion),region=region,
                               water=int(water),occupancy=len(members),salt=int(cd[near]<=.55),
                               features=int(features[i]),exit=int(outcomes[0,i]),turnover=int(outcomes[1,i]),
                               return_bits=int(outcomes[2,i]),turn_return=int(outcomes[3,i]),
                               coarse_return=int(outcomes[4,i]))


if __name__=="__main__":
    dest = OUT/"cases"
    dest.mkdir(exist_ok=True)
    for seed in SEEDS:
        write(dest/f"{seed}.tsv.gz",cases(seed))

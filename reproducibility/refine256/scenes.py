"""Create signed-axis 3-D viewpoint tasks with two defined interventions."""
import argparse
import csv
import hashlib
import itertools
import random
from pathlib import Path


def write_tsv(path, rows):
    with path.open("w", newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def flip(axis):
    return ("-" if axis[0]=="+" else "+")+axis[1]


def frames():
    result=[]
    for perm in itertools.permutations(range(3)):
        inv=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        for sign in itertools.product((-1,1),repeat=3):
            if sign[0]*sign[1]*sign[2]*(-1)**inv==1:
                result.append(tuple(("+" if s==1 else "-")+"xyz"[i] for s,i in zip(sign,perm)))
    return result


def rotate_axis(axis, rot):
    new=rot["xyz".index(axis[1])]
    return new if axis[0]=="+" else flip(new)


def rotate_point(point, rot):
    out=[0]*3
    for x,axis in zip(point,rot):
        out["xyz".index(axis[1])]=(1 if axis[0]=="+" else -1)*x
    return out


def generate(seed):
    rng=random.Random(seed)
    orientations=frames()
    rows=[]
    for scene in range(1,21):
        observer=[rng.randint(-4,4) for _ in range(3)]
        target=[x+rng.choice([-4,-3,-2,-1,1,2,3,4]) for x in observer]
        frame=rng.choice(orientations)
        rot=rng.choice([r for r in orientations if r!=("+x","+y","+z")])
        conditions=[("base",observer,target,frame),("world",rotate_point(observer,rot),rotate_point(target,rot),
                    tuple(rotate_axis(v,rot) for v in frame)),("roll",observer,target,(frame[1],flip(frame[0]),frame[2]))]
        for condition,o,t,f in conditions:
            rows.append(dict(scene=scene,condition=condition,origin=",".join(map(str,o)),target=",".join(map(str,t)),
                             right=f[0],up=f[1],forward=f[2]))
    return rows


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("seed",type=Path);p.add_argument("out",type=Path)
    args=p.parse_args();seed=args.seed.read_text().strip()
    write_tsv(args.out,generate(seed))
    print("Seed commitment",hashlib.sha256(seed.encode()).hexdigest())

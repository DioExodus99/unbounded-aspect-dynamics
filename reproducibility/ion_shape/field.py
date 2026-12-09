"""Solve and independently check a coupled grid from two ion-based inputs."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy import fft

from shape import HERE, coordinates, shell_at
from compress import EXPECTED
import hashlib


def stencil(u, strength):
    lap = 6*u
    for axis in range(3):
        lap -= np.roll(u, 1, axis=axis)
        lap -= np.roll(u, -1, axis=axis)
    return u + strength*lap


def solve(rhs, strength):
    n = rhs.shape[0]
    spec = 4*np.sin(np.pi*np.arange(n)/n)**2
    denom = 1 + strength*(spec[:,None,None]+spec[None,:,None]+spec[None,None,:n//2+1])
    return fft.irfftn(fft.rfftn(rhs)/denom, s=rhs.shape)


def sources(source, n):
    if hashlib.sha256(source.read_bytes()).hexdigest() != EXPECTED:
        raise ValueError("Expected pinned trajectory")
    with (HERE.parents[1]/"results/focal_view/phases.tsv").open() as f:
        t = int(next(csv.DictReader(f,delimiter="\t"))["index"])
    data = coordinates(source)
    now, past = data[t], data[t-1]
    charges, exchanges = np.zeros((2,n,n,n), dtype=np.float64)
    def add(field, pos, weight):
        cell = tuple(np.floor((pos % now["box"])/now["box"]*n).astype(int) % n)
        field[cell] += weight
    for xyz in now["sodium"]:
        add(charges, xyz, 1)
    for xyz in now["chloride"]:
        add(charges, xyz, -1)
    for i in range(len(now["sodium"])):
        d = np.linalg.norm(now["pair"][i],axis=1)
        j = int(np.argmin(d))
        if d[j] <= 3.48:
            continue
        new = shell_at(now,i,j,3.2)[3]
        old = shell_at(past,i,j,3.2)[3]
        for site in new-old:
            add(exchanges, now["sodium"][i]+now["water"][i,site], 1)
        for site in old-new:
            add(exchanges, past["sodium"][i]+past["water"][i,site], -1)
    return t, {"ion_charge":charges, "water_exchange":exchanges}


def main(source, out, expanded):
    n, strength = 128, .75
    t, fields = sources(source, n)
    summaries, sparse = [], []
    for name, rhs in fields.items():
        coords = np.argwhere(rhs != 0)
        for xyz in coords:
            sparse.append([name, *xyz, int(rhs[tuple(xyz)])])
        assert len(coords) > 0
        u = solve(rhs,strength)
        errors = abs(stencil(u,strength)-rhs)
        assert errors.max() < 1e-12 and np.sum(errors > 1e-12) == 0
        summaries.append(dict(field=name, frame=t, n=n, strength=strength, equations=u.size,
                              source_cells=len(coords), source_sum=float(rhs.sum()), maximum_abs_residual=errors.max(),
                              rms_residual=float(np.sqrt(np.mean(errors**2))), cells_over_1e_12=int(np.sum(errors>1e-12))))
        if expanded:
            np.save(out/(name+".npy"),u)
    # Verify the transform independently on a small dense periodic operator.
    small = (4,4,4)
    eye = np.eye(np.prod(small))
    matrix = np.stack([stencil(row.reshape(small), strength).ravel() for row in eye], axis=1)
    rhs = np.arange(64).reshape(small) % 7
    direct = np.linalg.solve(matrix,rhs.ravel()).reshape(small)
    assert np.max(np.abs(direct-solve(rhs,strength))) < 1e-12
    with (out/"field_sources.tsv").open("w") as f:
        w = csv.writer(f, delimiter="\t",lineterminator="\n")
        w.writerow(["field","i","j","k","rhs"])
        w.writerows(sparse)
    (out/"field_checks.json").write_text(json.dumps(summaries,indent=2)+"\n")
    print(json.dumps(summaries))


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("trajectory",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--expanded",action="store_true",help="Write the dense float64 fields")
    args=p.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    main(args.trajectory,args.out,args.expanded)

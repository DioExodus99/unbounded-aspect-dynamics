"""Spherical relations for dimensionless paired readings."""
import numpy as np


def lift(pairs):
    p = np.asarray(pairs, dtype=float)
    r = np.sum(p*p, axis=-1)
    return np.concatenate((2*p, (r-1)[..., None]), axis=-1) / (1+r)[..., None]


def degrees_between(first, second):
    p, q = lift(first), lift(second)
    return np.degrees(2*np.arcsin(np.clip(np.linalg.norm(p-q, axis=-1)/2, 0, 1)))


def off_line(first, second, u, v):
    # u*a+v*b=k maps to (u,v,k) dot (X,Y,Z)=k.
    k = np.asarray(first) @ np.array([u,v])
    n = np.stack([np.full_like(k, u), np.full_like(k, v), k], axis=-1)
    norm = np.linalg.norm(n, axis=-1)
    latitude = np.arcsin(np.clip(np.sum(lift(second)*n, axis=-1)/norm, -1, 1))
    return np.degrees(abs(latitude - np.arcsin(k/norm)))


def verify():
    p = np.array([(a,b) for a in (-1,-.3,0,.4,1) for b in (-1,0,.5,1)])
    xyz = lift(p)
    checks = {"max_unit_norm_residual": float(abs(np.linalg.norm(xyz,axis=1)-1).max()),
              "max_inverse_residual": float(abs(xyz[:,:2]/(1-xyz[:,2,None])-p).max())}
    for name, (u,v) in {"difference":(-1,1),"reverse_difference":(1,-1),"second":(0,1)}.items():
        k = p @ [u,v]
        shifted = p + .25*np.array([v,-u])
        x,y,z = lift(shifted).T
        checks[name+"_residual"] = float(abs(u*x+v*y+k*z-k).max())
    assert max(checks.values()) < 1e-12
    return checks

"""Matched mass movies, blinded tag counts, and exact equal-prior error."""
import hashlib

import numpy as np
from scipy.stats import binom

from empirical import dne

RATES = np.array([0, .10, .35, 1.])
TIMES = (1, 2, 4, 8)
DEPTHS = (4, 16, 64, 256)
METHODS = ("fraction", "dne", "root", "likelihood")
REPEATS = 128


def tag(rate, t, background, sensitivity):
    return background + (1-background)*sensitivity*(1-rate)**t


def mass_movie(t):
    # A moving patch changes heading. Anonymous particles fill the same grid
    # sites irrespective of which ancestry supplies them.
    frames = []
    x,y = np.meshgrid(np.arange(32),np.arange(24))
    for k in range(t+1):
        cx,cy = 4+k, 7+k//3
        frames.append(np.maximum(0, 5-abs(x-cx)-abs(y-cy)).astype("u1"))
    return hashlib.sha256(np.stack(frames).tobytes()).hexdigest()


def scores(n, t, sens, bg):
    observed = np.arange(n+1)/n
    start = tag(0, t, bg, sens)
    ref = tag(RATES,t,bg,sens)
    observed_sphere = dne(np.full_like(observed,start),observed)
    ref_sphere = dne(np.full_like(ref,start),ref)
    obs_angle, ref_angle = np.arcsin(np.sqrt(observed)), np.arcsin(np.sqrt(ref))
    # Chord and geodesic distance on the same unit sphere have identical ranks.
    distances = [abs(observed[:,None]-ref),
                 np.linalg.norm(observed_sphere[:,None,:]-ref_sphere,axis=-1),
                 abs(obs_angle[:,None]-ref_angle),
                 -binom.logpmf(np.arange(n+1)[:,None],n,ref)]
    weights = {}
    for name, loss in zip(METHODS,distances):
        winners = abs(loss-loss.min(axis=1,keepdims=True)) < 1e-12
        weights[name] = winners/winners.sum(axis=1,keepdims=True)
    return weights


def simulation():
    cases = []
    for i,rate in enumerate(RATES):
        for j,sens in enumerate((.15,.50,.90)):
            for k,n in enumerate(DEPTHS):
                for m,t in enumerate(TIMES):
                    p = tag(rate,t,.05,sens)
                    fit, stress = scores(n,t,sens,.05), scores(n,t,.50,.05)
                    for seed in range(5):
                        rng = np.random.default_rng(np.random.SeedSequence([5555,i,j,k,m,seed]))
                        counts = rng.binomial(n,p,size=REPEATS)
                        hist = np.bincount(counts,minlength=n+1)
                        observed = np.flatnonzero(hist)
                        stats = {}
                        for name in METHODS:
                            stats[name] = fit[name][counts,i].mean()
                            stats["fixed_"+name] = stress[name][counts,i].mean()
                        cases.append(dict(phase=5819+len(cases), rate=rate, sensitivity=sens,
                                          depth=n, delay=t, seed=seed,trials=REPEATS,
                                          source_survival=(1-rate)**t,tag_probability=p,
                                          mean_count=counts.mean(),movie_sha256=mass_movie(t),**stats,
                                          count_hist=",".join(f"{v}:{hist[v]}" for v in observed)))
    return cases


def overlap(n, p, q):
    k = np.arange(n+1)
    return np.minimum(binom.pmf(k,n,p),binom.pmf(k,n,q)).sum()/2


def affinity(p, q):
    return min(1., np.sqrt(p*q)+np.sqrt((1-p)*(1-q)))


def bounds(n,p,q):
    a = affinity(p,q)**n
    # Rationalized lower bound is stable near zero.
    return a*a/(2*(1+np.sqrt(max(0,1-a*a)))), a/2


def controls():
    cases, designs = [], []
    for n in DEPTHS:
        for t in TIMES:
            for b in (0,.05,.15,.30):
                for s in (.10,.25,.50,.70):
                    p,q = tag(0,t,b,s),tag(.35,t,b,s)
                    lo,hi = bounds(n,p,q)
                    cases.append(dict(phase=6779+len(cases), depth=n,delay=t,background=b,
                                      sensitivity=s,p_persist=p,p_renew=q,exact_error=overlap(n,p,q),
                                      affinity=affinity(p,q),sphere_lower=lo,sphere_upper=hi))
    for t in range(1,21):
        p,q = tag(0,t,.05,.5),tag(.10,t,.05,.5)
        exact = next((n for n in range(1,513) if overlap(n,p,q)<=.10),None)
        certified = next((n for n in range(1,513) if bounds(n,p,q)[1]<=.10),None)
        designs.append(dict(phase=7035+len(designs),delay=t,p_persist=p,p_renew=q,
                            exact_depth=exact,sphere_depth=certified,
                            error_at_exact=overlap(exact,p,q) if exact else None,
                            error_one_less=overlap(exact-1,p,q) if exact else None,
                            error_at_limit=overlap(512,p,q),sphere_upper_at_limit=bounds(512,p,q)[1]))
    return cases,designs

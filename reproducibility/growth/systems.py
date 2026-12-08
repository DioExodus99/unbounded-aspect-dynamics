"""A matched common-cue experiment and finite-inventory cluster calculations."""
from math import comb

import numpy as np


def sphere_angle(p, q):
    return np.rad2deg(abs(np.arcsin(np.sqrt(p))-np.arcsin(np.sqrt(q))))


def intervention():
    records = []
    for j,e in enumerate((.05,.20,.35,.50)):
        for seed in range(8):
            rng=np.random.default_rng(np.random.SeedSequence([7035,j,seed]))
            shape=(128,128)
            cue=rng.random(shape)<.5
            assigned=rng.random(shape)<.5
            flip=rng.random(shape)<e
            follow_a=rng.random(shape)<.1
            follow_b=rng.random(shape)<.1
            def group(a, b):
                return np.stack([a,b,a^follow_a,b^follow_b],axis=-1).sum(axis=-1)
            # Each column is a sender tick. B and its follower are read one tick later.
            passive = cue.copy()
            b_link=passive^flip
            b_shared=cue^flip
            diff=int(np.sum(group(passive,b_link)!=group(passive,b_shared)))
            for model, receiver in (("link",assigned^flip),("shared",cue^flip)):
                p0=receiver[~assigned].mean()
                p1=receiver[assigned].mean()
                theory=(1-2*e) if model=="link" else 0.
                records.append(dict(receiver_error=e,seed=seed,model=model,groups=128,ticks=128,
                                    passive_group_mismatches=diff,p0=p0,p1=p1,
                                    signed_effect=p1-p0,absolute_effect=abs(p1-p0),
                                    sphere_degrees=sphere_angle(p0,p1),expected_signed=theory,
                                    expected_degrees=sphere_angle(e,1-e) if model=="link" else 0.))
    return records


def hit(start, total, strength, nucleation, steps=512, goal=64):
    # State i has i units in the cluster and total-i units in the bath.
    cap=min(total,goal)
    x=np.zeros(cap+1)
    x[start]=1
    i=np.arange(1,cap+1)
    odds=strength*(total-i)/total
    up=odds/(1+odds)
    down=1/(1+odds)
    if cap==goal:
        up[-1]=down[-1]=0
    for _ in range(steps):
        y=np.zeros_like(x)
        y[0]=(1-nucleation)*x[0]
        y[1]=nucleation*x[0]
        y[2:]+=x[1:-1]*up[:-1]
        y[:-1]+=x[1:]*down
        if cap==goal:
            y[-1]+=x[-1]
        x=y
    assert abs(x.sum()-1)<2e-12 and np.all(x>=0)
    return x[-1] if cap==goal else 0.


def eventual(start,total,strength,goal=64):
    if total<goal:
        return 0.
    ratio=total/(strength*(total-np.arange(1,goal)))
    weights=np.r_[1.,np.cumprod(ratio)]
    return weights[:start].sum()/weights.sum()


def regrowth():
    dynamics, cores=[],[]
    for s in (1,4,16):
        for total in (32,64,128):
            for strength in (.5,1,2,4):
                seeded=hit(s,total,strength,0)
                dispersed=hit(0,total,strength,.01)
                negative=hit(0,total,strength,0)
                limit=eventual(s,total,strength)
                assert seeded<=limit+1e-12
                dynamics.append(dict(seed_size=s,inventory=total,strength=strength,steps=512,
                                     seeded=seeded,dispersed=dispersed,dispersed_no_nucleation=negative,
                                     eventual_seeded=limit,signed_seed_minus_dispersed=seeded-dispersed,
                                     sphere_degrees=sphere_angle(seeded,dispersed)))
        samples=min(4,s)
        all_parent=comb(s,samples)/comb(64,samples)
        a=np.sqrt(all_parent)
        cores.append(dict(parent_units=s,final_units=64,core_samples=samples,
                          bulk_tag_fraction=s/64,bulk_error=.5,bulk_angle_deg=0.,
                          core_error=all_parent/2,core_angle_deg=np.rad2deg(np.arccos(a)),
                          core_lower=a*a/(2*(1+np.sqrt(1-a*a))),core_upper=a/2))
    return dynamics,cores

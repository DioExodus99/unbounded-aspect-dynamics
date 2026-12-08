"""Label transport and reduced model of 20 fixed ionic sources and two tracer labels."""
from hashlib import sha256
from itertools import product
from math import exp, hypot, sqrt, atan2, degrees

import numpy as np
import pandas as pd

from human import save


def wave(hops,delay,times,reverse,carrier,cut=False):
    """Two constructions: follow each tag in space or trigger the next local event."""
    order=list(range(hops+1))
    if reverse: order.reverse()
    trace=set()
    labels=set()
    if carrier:
        for token in times:
            for j,site in enumerate(order):
                if cut and j>hops//2: break
                trace.add((token+j*delay,site))
                if j==hops: labels.add((token+j*delay,order[0]))
    else:
        queue=[(t,0) for t in times]
        while queue:
            t,j=queue.pop()
            trace.add((t,order[j]))
            if j==hops:
                labels.add((t,order[j]))
            elif not cut or j!=hops//2:
                queue.append((t+delay,j+1))
    return trace,labels


def transport():
    patterns={"single":[1],"pair":[1,4],"periodic":[1,4,7,10],"irregular":[1,2,7,15]}
    rows=[]
    for hops,delay,pattern,reverse in product((2,4,8,16),(1,2,4,8),patterns,(False,True)):
        arguments=(hops,delay,patterns[pattern],reverse)
        carrier,ct=wave(*arguments,True)
        relay,rt=wave(*arguments,False)
        cut_c,cut_tags=wave(*arguments,True,True)
        cut_r,cut_local=wave(*arguments,False,True)
        assert carrier==relay and cut_c==cut_r and not cut_tags and not cut_local and ct.isdisjoint(rt)
        source=hops if reverse else 0
        rows.append(dict(phase=5277+len(rows),hops=hops,delay=delay,pattern=pattern,direction="reverse" if reverse else "forward",
                         activity_events=len(carrier),different_events=len(carrier^relay),cut_events=len(cut_c),
                         cut_different_events=len(cut_c^cut_r),arrivals=len(ct),arrivals_after_cut=len(cut_tags),
                         first_arrival=min(t for t,_ in ct),carrier_source_labels=sum(site==source for _,site in ct),
                         relay_source_labels=sum(site==source for _,site in rt)))
    return rows


# Diffusion coefficients in nm²/ns. Values are dilute-solution references at 25 °C.
IONS={"K":(1,1.960),"Na":(1,1.330),"Ca":(2,.793),"Mg":(2,.705),"Cl":(-1,2.030)}
WIDTHS=(.25,.5,1.,2.,4.)
SALTS=(1,10,50,150)


def tracers(species,x,composition,width):
    d=np.array([IONS[k][1] for k in species])
    def sample(arm):
        seed=int.from_bytes(sha256(f"UAD/ion-tracing/{composition}/{width}/{arm}".encode()).digest(),"big")
        rng=np.random.default_rng(seed)
        a=rng.integers(20,size=512)
        b=rng.integers(19,size=512)
        b+=b>=a
        r=np.zeros((512,3))
        r[:,0]=x[a]-x[b]
        # Difference of the two independent label localization errors.
        observed0=r+rng.normal(0,sqrt(2)*.5,r.shape)
        jump=rng.normal(0,1,r.shape)*np.sqrt(2*(d[a]+d[b]))[:,None] if arm=="free" else 0
        observed1=r+jump+rng.normal(0,sqrt(2)*.5,r.shape)
        return abs(np.linalg.norm(observed1,axis=1)-np.linalg.norm(observed0,axis=1))
    threshold=float(np.quantile(sample("calibration"),.95))
    return threshold,int(np.sum(sample("rigid")>threshold)),int(np.sum(sample("free")>threshold))


def clusters():
    rows=[]
    for comp,width in product(("K","Na","Ca","Mg","KCl"),WIDTHS):
        species=[comp]*20 if comp!="KCl" else ["K"]*10+["Cl"]*10
        pos=np.linspace(-width,width,20)
        q=[IONS[k][0] for k in species]
        ds=[IONS[k][1] for k in species]
        threshold,fp,tp=tracers(species,pos,comp,width)
        for salt in SALTS:
            length=.304/sqrt(salt/1000)
            def potential(probe):
                return sum(z*exp(-abs(probe-x)/length)/abs(probe-x) for z,x in zip(q,pos))
            left,right=potential(-8),potential(8)
            point=sum(q)*exp(-8/length)/8
            norm=hypot(left,right)
            # Angle to the positive-left probe axis, signed by the right probe.
            rows.append(dict(phase=5455+len(rows),composition=comp,halfwidth_nm=width,background_mM=salt,charge_e=sum(q),
                        screening_nm=length,left=left,right=right,point_probe=point,vector_norm=norm,
                        direction_deg=degrees(atan2(right,left)),left_unit=left/norm,right_unit=right/norm,
                        point_error_norm=hypot(left-point,right-point),free_pair_growth_nm2=12*np.mean(ds),rigid_pair_growth_nm2=0,
                        threshold_nm=threshold,free_flagged=tp,rigid_flagged=fp,test_per_arm=512))
    return rows


def run(out):
    save(pd.DataFrame(transport()),out/"transport.tsv")
    save(pd.DataFrame(clusters()),out/"clusters.tsv")

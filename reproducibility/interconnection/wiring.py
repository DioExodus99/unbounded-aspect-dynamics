"""Exact 256-bit synchronous routing, arbitrary shared input and forked interventions."""
from hashlib import sha256
from itertools import product
from math import acos, degrees, sqrt
from random import Random

BITS = 256
ALL = (1<<BITS)-1
ROUTES = ("none","A_to_B","B_to_A","both")
WIDTHS = (0,16,64,256)
SHARED = (0,128,256)


def masks(seed, widths):
    bits = Random(seed).sample(range(BITS), BITS)
    return {n:sum(1<<k for k in bits[:n]) for n in widths}


def world(block,trial):
    prefix=f"UAD/interconnection/v1/{block}/{trial}/".encode()
    def number(label):
        return int.from_bytes(sha256(prefix+label.encode()).digest(),"big")
    return (number("A"),number("B"),number("common"),masks(number("common-mask"),SHARED),
            masks(number("AB-mask"),WIDTHS),masks(number("BA-mask"),WIDTHS))


def select(old, donor, mask):
    return old ^ ((old ^ donor) & mask)


def outputs(a,b,ab,ba):
    return select(a,b,ba),select(b,a,ab)


def dependence_angle(counts):
    # Index = 2*a + b; compare the joint distribution with independent marginals.
    n=sum(counts)
    p=[k/n for k in counts]
    a=[p[0]+p[1],p[2]+p[3]]
    b=[p[0]+p[2],p[1]+p[3]]
    affinity=sum(sqrt(p[2*i+j]*a[i]*b[j]) for i,j in product(range(2),repeat=2))
    return degrees(acos(min(1.,affinity)))


def run():
    rows=[]
    for block in range(8):
        worlds = [world(block,t) for t in range(256)]
        for shared,route,w in product(SHARED,ROUTES,WIDTHS):
            counts=[0]*4
            effect_ab=effect_ba=0
            for private_a,private_b,c,common_masks,ab_masks,ba_masks in worlds:
                a=select(private_a,c,common_masks[shared])
                b=select(private_b,c,common_masks[shared])
                ab=ab_masks[w] if route in ("A_to_B","both") else 0
                ba=ba_masks[w] if route in ("B_to_A","both") else 0
                ya,yb=outputs(a,b,ab,ba)
                _,yb_flip=outputs(a^ALL,b,ab,ba)
                ya_flip,_=outputs(a,b^ALL,ab,ba)
                effect_ab += (yb^yb_flip).bit_count()
                effect_ba += (ya^ya_flip).bit_count()
                both=(ya&yb).bit_count()
                only_a=ya.bit_count()-both
                only_b=yb.bit_count()-both
                for j,num in enumerate((BITS-both-only_a-only_b,only_b,only_a,both)):
                    counts[j]+=num
            n=256*BITS
            ab_rate,ba_rate=effect_ab/n,effect_ba/n
            rows.append(dict(phase=3551+len(rows),seed_block=block,common_bits=shared,wiring=route,width=w,
                             n00=counts[0],n01=counts[1],n10=counts[2],n11=counts[3],
                             agreement=(counts[0]+counts[3])/n,dependence_deg=dependence_angle(counts),
                             effect_ab=ab_rate,effect_ba=ba_rate,
                             ab_angle=degrees(acos(1-2*ab_rate)),ba_angle=degrees(acos(1-2*ba_rate))))
    return rows


def classify(rows):
    matrices={name:dict(tp=0,fp=0,fn=0,tn=0) for name in ("agreement","intervention")}
    for r in rows:
        truth=r["width"]>0 and r["wiring"]!="none"
        for name,positive in (("agreement",r["agreement"]>=.75),
                              ("intervention",max(r["effect_ab"],r["effect_ba"])>0)):
            code=("t" if truth==positive else "f")+("p" if positive else "n")
            matrices[name][code]+=1
    return matrices

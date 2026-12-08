"""Mass-conserving parent/ambient bookkeeping for two generations of ion groups."""
from hashlib import sha256
from math import comb
from itertools import product

import numpy as np
import pandas as pd

from human import save

COMPS=("K","Na","Ca","Mg","KCl")
SIZES=(20,200,2000,20000)
ORIGINS=("fragmentation","recruitment","mixed","common_drive")


def run(out):
    aggregate=[];sites=[]
    for comp,n in product(COMPS,SIZES):
        rng=np.random.default_rng(int.from_bytes(sha256(f"UAD/parent-to-daughter/{comp}/{n}".encode()).digest(),"big"))
        # parent IDs [0,n) and matching locally available IDs [n,2n)
        parent=np.arange(n)
        if comp=="KCl": charges=np.where(parent<n//2,1,-1)
        else: charges=np.full(n,2 if comp in ("Ca","Mg") else 1)
        valence=np.tile(charges,2)
        order=rng.permutation(n)
        mixed=rng.permutation(n)<n//4
        reference=None
        for mechanism in ORIGINS:
            eligible=parent<n if mechanism=="fragmentation" else mixed if mechanism=="mixed" else parent<0
            material=parent+np.where(eligible,0,n)
            bulk=parent+np.where(eligible,n,0)
            assert np.array_equal(np.sort(np.r_[material,bulk]),np.arange(2*n))
            assert valence[material].sum()+valence[bulk].sum()==2*charges.sum()
            count=int(eligible.sum())
            assert np.array_equal(valence[material],charges)
            destination=[]
            for d,idx in enumerate(np.array_split(order,4)):
                for g,leaf in enumerate(np.array_split(idx,4)):
                    ids=material[leaf]
                    ancestry=int((ids<n).sum())
                    sites.append(dict(composition=comp,size=n,mechanism=mechanism,daughter=d+1,granddaughter=g+1,
                                dose_time_tick=2,count=len(ids),charge_e=int(valence[ids].sum()),
                                parent_labeled=ancestry,with_parent_off=len(ids) if mechanism=="common_drive" else 0,
                                after_label_intercept=len(ids)-ancestry))
                    destination.append(len(ids))
            p=np.array(destination)/n
            if reference is None: reference=p
            assert np.array_equal(p,reference)
            aggregate.append(dict(composition=comp,size=n,mechanism=mechanism,first_gen_count=n,second_gen_count=sum(destination),
                source_charge_e=int(charges.sum()),child_charge_e=int(valence[material].sum()),ambient_final_charge_e=int(valence[bulk].sum()),
                parent_labels_gen1=count,parent_labels_gen2=count,parent_off_survivors=n if mechanism=="common_drive" else 0,
                intercept_survivors=n-count,tv_from_fragmentation=float(abs(p-reference).sum()/2),
                sphere_deg_from_fragmentation=float(np.degrees(2*np.arcsin(np.linalg.norm(np.sqrt(p)-np.sqrt(reference))/2))),
                miss_parent_in_four=comb(n-count,4)/comb(n,4)))
    save(pd.DataFrame(aggregate),out/"parent_daughter.tsv")
    save(pd.DataFrame(sites),out/"lineage_sites.tsv")

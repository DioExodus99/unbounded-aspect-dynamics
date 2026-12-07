"""Measure the pinned gpt-oss attention function with 256-dimensional inputs."""
import argparse
from pathlib import Path
import sys
import math
from itertools import product

import numpy as np
import pandas as pd
import torch

from memory import world
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"pov"))
from analyze_code import original_attention


def bipolar(code):
    bits=np.unpackbits(np.frombuffer(code,dtype=np.uint8))
    return torch.tensor(2*bits.astype(float)-1,dtype=torch.float64)


def run(source,out):
    torch.set_num_threads(1)
    sdpa=original_attention(source)
    cases=[]
    for seed in range(4):
        codes,_,_,_,flips,_=world(32000+seed,0)
        for n,nb,anchor in product((2,4,16,64),(0,32,64,128),(0,1)):
            probe=int.from_bytes(codes[anchor],"big")^sum(1<<j for j in flips[:nb])
            q=torch.zeros((n+2,1,1,256),dtype=torch.float64)
            k=torch.zeros((n+2,1,256),dtype=torch.float64)
            v=torch.zeros_like(k);s=torch.zeros(1,dtype=torch.float64)
            q[n,0,0]=bipolar(probe.to_bytes(32,"big"))
            for j in range(n):
                k[j,0]=bipolar(codes[j])
            def output(t):
                return sdpa(q,k,t,s,1/16)[n,0].item()
            baseline=output(v)
            readings=[]
            for j in (0,1,n+1):
                intervene=v.clone();intervene[j,0,0]=1
                readings.append(output(intervene)-baseline)
            distances=[(probe^int.from_bytes(c,"big")).bit_count() for c in codes[:n]]
            w=[math.exp((256-2*d)/16) for d in distances]
            total=2+sum(w) # zero current key plus zero-logit attention sink
            err=max(abs(readings[j]-w[j]/total) for j in (0,1))
            assert nb==distances[anchor] and err<1e-12 and readings[2]==0
            a,b,future=readings
            cases.append(dict(phase=3265+len(cases),seed=seed,load=n,flips=nb,selected=anchor,d0=distances[0],
                         d1=distances[1],selected_logit=(256-2*nb)/16,A=a,B=b,other=1-a-b,
                         selected_weight=readings[anchor],future=future,analytic_error=err))
    pd.DataFrame(cases).to_csv(out/"attention.tsv",index=False,sep="\t",float_format="%.15g")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("out",type=Path)
    args=p.parse_args();run(args.source,args.out)

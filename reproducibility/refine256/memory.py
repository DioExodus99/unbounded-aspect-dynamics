"""Matched binary associative memories, full per-world decoded poses and scores."""
import argparse
from hashlib import sha256
from pathlib import Path
import random

import numpy as np
import pandas as pd

LOADS=(1,4,16,64)
WIDTHS=(32,64,128,256)
NOISE=(0,1,2,4)  # eighths of the active width
METHODS=("bound","bag","wrong_role")
DIRS=((0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1))
DOMAIN=b"UAD/refine256/v1/"


def world(block, trial):
    prefix=DOMAIN+block.to_bytes(2,"big")+trial.to_bytes(2,"big")
    book=[sha256(prefix+b"/code/"+bytes([i])).digest() for i in range(256)]
    rng=random.Random(int.from_bytes(sha256(prefix+b"/schedule").digest(),"big"))
    roles=rng.sample(range(128),65)
    states=rng.sample(range(128),64)
    target=(4*rng.randrange(4)+1,4*rng.randrange(4)+2)
    bit_order=rng.sample(range(256),256)
    tie=int.from_bytes(sha256(prefix+b"/tie").digest(),"big")
    return book,roles,states,target,bit_order,tie


def perspectives(target):
    # Positions in multiples of four; unequal dx/dy parities rule out all eight heading ties.
    ans=[]
    for pose in range(128):
        cell,h=divmod(pose,8)
        dx,dy=target[0]-4*(cell%4),target[1]-4*(cell//4)
        hx,hy=DIRS[h]
        right,front=dx*hy-dy*hx,dx*hx+dy*hy
        assert right and front
        ans.append(2*int(right>0)+int(front>0))
    return np.array(ans,dtype=np.uint8)


def bundles(words, tie):
    packed=np.frombuffer(b"".join(w.to_bytes(32,"big") for w in words),dtype=np.uint8).reshape(-1,32)
    counts=np.cumsum(np.unpackbits(packed,axis=1),axis=0,dtype=np.uint8)
    tie_bits=np.unpackbits(np.frombuffer(tie.to_bytes(32,"big"),dtype=np.uint8))
    out=[]
    for n in LOADS:
        votes=2*counts[n-1]
        bits=(votes>n)|((votes==n)&(tie_bits==1))
        out.append(int.from_bytes(np.packbits(bits).tobytes(),"big"))
    return out


def closest(probe, book):
    distances=[(probe^v).bit_count() for v in book]
    return distances.index(min(distances))


def run(out):
    (out/"decoded").mkdir(parents=True,exist_ok=True)
    counters=np.zeros((16,4,4,4,3,3),dtype=np.uint32)
    phase_rows=[]
    for block in range(16):
        per_world=np.empty((256,4,4,4,3),dtype=np.uint8)
        for trial in range(256):
            raw,roles,states,target,order,tie=world(block,trial)
            codes=list(map(lambda b:int.from_bytes(b,"big"),raw))
            rb,poses=codes[:128],codes[128:]
            words=[rb[r]^poses[s] for r,s in zip(roles,states)]
            bound=bundles(words,tie)
            bag=bundles([poses[s] for s in states],tie)
            for wi,width in enumerate(WIDTHS):
                mask=(1<<width)-1
                candidates=[v&mask for v in poses]
                flips=[bit for bit in order if bit<width]
                noise_masks=[sum(1<<bit for bit in flips[:width*n//8]) for n in NOISE]
                for ni,nmask in enumerate(noise_masks):
                    for li,n in enumerate(LOADS):
                        key=roles[0]
                        wrong=roles[1] # absent at load one, stored otherwise
                        probes=((bound[li]^rb[key]^nmask)&mask,(bag[li]^nmask)&mask,
                                (bound[li]^rb[wrong]^nmask)&mask)
                        per_world[trial,li,ni,wi]=[closest(p,candidates) for p in probes]
            predicted=per_world[trial]
            labels=perspectives(target)
            correct=labels[states[0]]
            decoded=labels[predicted]
            counters[block,...,0]+=(decoded//2==correct//2)
            counters[block,...,1]+=(decoded==correct)
            counters[block,...,2]+=(predicted==states[0])
        (out/"decoded"/f"block_{block:02}.bin").write_bytes(per_world.tobytes())
    for block in range(16):
        for li,n in enumerate(LOADS):
            for ni,nflip in enumerate(NOISE):
                phase=3009+16*block+4*li+ni
                for wi,width in enumerate(WIDTHS):
                    for mi,method in enumerate(METHODS):
                        side,joint,pose=map(int,counters[block,li,ni,wi,mi])
                        a,b=side/256,joint/256
                        phase_rows.append(dict(phase=phase,block=block,worlds=256,load=n,width=width,
                            flip_bits=width*nflip//8,noise_fraction=nflip/8,method=method,side=side,
                            joint=joint,pose=pose,H0=np.sqrt(1-a),H1=np.sqrt(a-b),H2=np.sqrt(b)))
    df=pd.DataFrame(phase_rows)
    df.to_csv(out/"memory.tsv",sep="\t",index=False,float_format="%.12g")
    ag=df.groupby(["load","noise_fraction","width","method"])
    summary=ag[["worlds","side","joint","pose"]].sum()
    summary=summary.assign(block_joint_sd=ag.joint.std()/256)
    summary.reset_index().to_csv(out/"memory_summary.tsv",sep="\t",index=False,float_format="%.12g")
    print("4096 matched worlds; 1048576 SHA-256 codewords; 786432 nearest-pose retrievals.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("out",type=Path)
    run(p.parse_args().out)

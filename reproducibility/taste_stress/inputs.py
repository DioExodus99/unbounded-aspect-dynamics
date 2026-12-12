"""Data and grid construction. Only aggregate results leave this process."""
from pathlib import Path
from itertools import product
import sys
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"reproducibility/taste_repeats"))
from data import workbook, ATTR, RECIPES, programs

START=105205
OUT=Path("results/taste_branches/stress")
NAMES="live repeat delivery sensor recall assay mixtures order sphere decision".split()
PANELS=["TDS","TCATA"]
R=[.1,.3,.5,.7,.9]
A=[.1,.2,.3,.4,.5]
V=[-1,-.5,0,.5,1]
J=[-.1,-.05,0,.05,.1]
GRID=[
 list(product(PANELS,ATTR[:5],range(1,11),range(1,11))),
 list(product(RECIPES,PANELS,ATTR[:5],range(2,11,2),range(2,11,2))),
 list(product(A,R,R,[0,.25,.5,.75],[1,2])),
 list(product(["simple","compensated"],A,R,R,[0,.5,1,2])),
 list(product([.55,.65,.75,.85,.95],R,R,[.55,.65,.75,.85],["same","inverse"])),
 list(product([.3,.4,.5,.6,.7],J,J,[.05,.15,.25,.35],["yes","no"])),
 list(product(A,[.5,.6,.7,.8,.9],R,[2,4,6,8],["stable","redrawn"])),
 list(product([0,.25,.5,.75,1],V,V,[4,5,6,7],[-.4,.4])),
 [],
 list(product([24,48,96,192,384],[.5,.55,.6,.65,.7],[.5,.52,.55,.58,.60],[.05,.10,.15,.20],[0,.05]))
]
GRID[8]=GRID[1]
assert all(len(s)==len(set(s))==1000 for s in GRID)
LABELS=[
 "{} {} on S12/S13, window {}/30, cutoff {}/10",
 "{} {} {}, window {}/30, cutoff {}/10",
 "amplitude {}, design {}, carry {}, lag {}, stages {}",
 "{} pulse, amplitude {}, oral {}, sensor {}, compression {}",
 "initial {}, retention {}, substitution {}, end accuracy {}, {} rule",
 "baseline {}, contact {}, removal {}, loss {} among {}",
 "rates {}/{}, first share {}, repeats {}, {} type",
 "start {}, position {}, history {}, slots {}, line {}",
 "{} {} {} repeat prediction, window {}/30, cutoff {}/10",
 "N {}, primary {}, control {}, margin {}, flips {}"
]
VALID=["S12","S13",*RECIPES,*[s+"_2" for s in RECIPES]]


def load_live(path):
    sheets=workbook(path)
    programs(sheets["Stimuli"])
    data={}
    for panel in PANELS:
        df=sheets[panel].dropna(subset=["Consumer"])
        people=sorted(df.Consumer.unique())
        assert len(people)==50
        for s in VALID:
            data[panel,s]=np.full((len(people),10,5,2),np.nan)
        for (person,s),block in df.groupby(["Consumer","Stimulus"]):
            if s not in VALID:
                continue
            t=block.Time.to_numpy(float)
            key=block.Attribute.to_numpy()
            if t[0]!=0 or t[-1]<=0 or key[-1]!="STOP" or list(key).count("STOP")!=1 or (np.diff(t)<0).any():
                continue
            levels=[]
            state=np.zeros(8)
            for lab,val in zip(key[:-1],block.Score.to_numpy()[:-1]):
                if panel=="TDS":
                    state.fill(0)
                state[ATTR.index(lab)]=int(val)
                levels.append(state[:5].copy())
            t=t/t[-1]
            w=np.arange(1,11)[:,None]/30
            begin=np.maximum(0,np.minimum(w,t[1:])-t[:-1])/w
            end=np.maximum(0,t[1:]-np.maximum(1-w,t[:-1]))/w
            data[panel,s][people.index(person)]=np.stack([begin@levels,end@levels],axis=-1)
    return data


def sample(data,f,args):
    if f==0:
        panel,label,w,t=args
        first,second="S12","S13"
    else:
        first,panel,label,w,t=args
        second=first+"_2"
    z=np.column_stack([data[panel,s][:,w-1,ATTR.index(label),:] for s in (first,second)])
    return z[np.isfinite(z).all(axis=1)],t/10

"""Read frozen assistant responses and apply a fixed image-based control to identical pixels."""
import csv
import numpy as np
from PIL import Image

def read(path):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


def phase_control(sheet,offset):
    dx,dy=(offset%2)*225,(offset//2)*104
    x,y=np.meshgrid(np.arange(48)-23.5,np.arange(48)-23.5)
    g=np.exp(-(x*x+y*y)/200)
    # Invert nearest-neighbor enlargement by sampling the destination pixel for each source center.
    indices=np.floor((np.arange(48)+0.5)*86/48).astype(int)
    evidence=[]
    for j in range(2):
        patch=np.asarray(sheet.crop((dx+4+91*j,dy+14,dx+4+91*j+86,dy+100)).convert("L"),dtype=float)
        patch=patch[np.ix_(indices,indices)]-127.5
        for t in (x+y,x-y):
            theta=2*np.pi*t/(8*np.sqrt(2))
            evidence.append(abs(np.sum(patch*g*np.exp(1j*theta))))
    winner=int(np.argmax(evidence))
    return "LR"[winner//2],("up","down")[winner%2]


def assistant_phases(pictures, frozen):
    answers=read(frozen)
    key=read(pictures/"key.tsv")
    assert len(key)==len(answers)==60
    out=[]
    for i,(gold,answer) in enumerate(zip(key,answers)):
        phase=893+i
        assert int(gold["phase"])==int(answer["phase"])==phase
        amp=int(gold["amplitude"])
        file=f"sheet_{i//10+1}.png"
        sheet=Image.open(pictures/file)
        control=phase_control(sheet,i%10)
        side,tilt=gold["assigned_side"],gold["assigned_tilt"]
        pos,angle=answer["side"],answer["tilt"]
        l,r=int(side==pos),int(tilt==angle)
        null=" With amplitude zero, the designated answers were arbitrary and no pattern was present." if not amp else ""
        out.append(dict(phase=phase,family="assistant images",comparison="Could the assistant locate the patch and identify its tilt?",
                        case=f"image {phase}",unit="binary score",source=f"../../results/glimpse/{file}",
                        n_left=1,n_right=1,left_label="side match",right_label="tilt match",left=l,right=r,
                        amplitude=amp,filter_side=int(control[0]==side),filter_tilt=int(control[1]==tilt),
                        detail=f"Sheet {i//10+1}, row {i%10//2+1}, column {i%2+1}. Amplitude was {amp} gray levels. "
                               f"The assistant chose {pos} and {angle}. The assigned labels were {side} and {tilt}. "
                               f"A sine/cosine template applied to the displayed pixels chose {control[0]} and {control[1]}. "
                               "Up means bars rising to the right. Down means bars falling to the right."+null))
    return out

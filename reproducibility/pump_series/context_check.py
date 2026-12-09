"""Post-scoring negative control and chart of event counts against angular exposure."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from shared import ROOT, tsv
from structures import coordinates, geometry, STAGES


def equal_shift(pdb_dir):
    stages={k:coordinates(k,pdb_dir) for k in STAGES}
    ca,ret=stages["6TK6"]
    common=set.intersection(*(set(points) for points,_ in stages.values()))
    keep=sorted(common,key=lambda k:(np.linalg.norm(ca[k]-ret[1]),k))[:200]
    axis = ret[2]-ret[0]
    shifted=ret+0.5*axis/np.linalg.norm(axis)
    values=[]
    for k in keep:
        d,h,_=geometry(ca[k],ret)
        ds,hs,_=geometry(ca[k],shifted)
        values.append((2*np.arcsin(np.clip(np.linalg.norm(h-hs)/2,0,1)),np.sqrt(np.mean((d-ds)**2))))
    values=np.array(values)
    return [dict(group=name,retinal_shift_A=0.5,median_angle_rad=np.median(sub[:,0]),
                 median_raw_radial_A=np.median(sub[:,1])) for name,sub in (("closest_50",values[:50]),("furthest_50",values[-50:]))]


def chart(out):
    with (out/"bins.tsv").open() as handle:
        rows=list(csv.DictReader(handle,delimiter="\t"))
    groups=("binding","dissociation")
    series=[np.array([sum(int(r["exposure_frames"]) for r in rows if r["outcome"]=="binding" and int(r["bin"])==i)
                      for i in range(5)])]
    for name in groups:
        series.append(np.array([sum(int(r["observed_bin"] or 0) for r in rows if r["outcome"]==name and int(r["bin"])==i)
                                for i in range(5)]))
    fig,ax=plt.subplots(figsize=(8,4.4),layout="constrained")
    labels=["Recorded time (22,700 samples)","Binding (6 events)","Dissociation (7 events)"]
    colors=["#546678","#007b72","#a64817"]
    for i,(v,label,color) in enumerate(zip(series,labels,colors)):
        bars=ax.bar(np.arange(5)+(i-1)*.25,100*v/v.sum(),.24,label=label,color=color)
        if i:
            ax.bar_label(bars,labels=[str(int(n)) if n else "" for n in v],padding=2,fontsize=9)
    ax.set(xticks=range(5),xticklabels=["<10°","10–<20°","20–<30°","30–<40°","≥40°"],
           xlabel="Motor rotation angle",ylabel="Share within each series (%)",ylim=(0,68))
    ax.set_title("Where sodium events occurred during simulated rotation",loc="left",fontweight="bold")
    ax.legend(loc="upper left",frameon=False,fontsize=8)
    ax.spines[["top","right"]].set_visible(False)
    fig.savefig(out/"angular_exposure.png",dpi=150,metadata={"Software":"UAD Phase series"})
    plt.close(fig)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=ROOT/"results"/"pump_series")
    parser.add_argument("--pdb-dir",type=Path)
    args=parser.parse_args()
    tsv(args.out/"equal_shift_control.tsv",equal_shift(args.pdb_dir))
    chart(args.out)

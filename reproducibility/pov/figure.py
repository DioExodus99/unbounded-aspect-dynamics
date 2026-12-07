"""Render the spherical report domain and four causal tests of the attention function."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from geometry import lift


def draw(folder):
    x=pd.read_csv(folder/"awakenings.tsv",sep="\t")
    x=x[x.scored==1]
    cases=pd.read_csv(folder/"attention.tsv",sep="\t").set_index("phase")
    fig,(ax,bar)=plt.subplots(1,2,figsize=(10.8,4.3),layout="constrained",gridspec_kw={"width_ratios":[1,1.15]})
    teal,purple,ink="#006e70","#795596","#183039"
    normal=np.array([.72,.20,-.67]); normal/=np.linalg.norm(normal)
    right=np.array([1.,-1.,0.]); right-=normal*np.dot(normal,right); right/=np.linalg.norm(right)
    up=np.cross(right,normal)
    if up@np.array([0,0,1])<0: up=-up
    def screen(d):
        return lift(d)@np.column_stack((right,up))
    def line(a,b,n,**kw):
        curve=screen(np.linspace(a,b,n))
        ax.plot(*curve.T,**kw)
    for v in np.linspace(.2,.8,4):
        line([v,0],[v,v],61,c="#d5dddf",lw=.7)
        line([v,v],[1,v],61,c="#d5dddf",lw=.7)
    for a,b in (([0,0],[1,0]),([1,0],[1,1]),([1,1],[0,0])):
        line(a,b,101,c="#607379",lw=1.2)
    for study,c,label in (("oudiette",teal,"Oudiette/Lacaux"),("zhang",purple,"Zhang")):
        sub=x[x.family==study]
        pos=screen(sub[["joint_any","joint_detail"]].to_numpy())
        ax.scatter(*pos.T,s=10,c=c,alpha=.36,label=label)
    for v,label,shift,align in [([0,0],"Negative report",(5,-6),"left"),
                                 ([1,0],"Experience without detail",(0,-11),"right"),
                                 ([1,1],"Recalled detail",(4,3),"left")]:
        loc=screen(np.array(v))
        ax.scatter(*loc,s=28,edgecolors=ink,facecolors="white",zorder=5)
        ax.annotate(label,loc,xytext=shift,textcoords="offset points",ha=align,fontsize=8,color=ink)
    ax.axis("equal"); ax.margins(.20);ax.axis("off")
    ax.set_title("Awakening-report forecasts on the sphere",fontsize=12,color=ink)
    ax.legend(loc="upper left",frameon=False,fontsize=8)
    phases=[2364,2396,2368,2400]
    pos=np.arange(4)
    for dx,key,color,label in [(-.17,"sensitivity_A",purple,"Change at A"),(.17,"sensitivity_B",teal,"Change at B")]:
        bars=bar.bar(pos+dx,cases.loc[phases,key],width=.32,color=color,label=label)
        bar.bar_label(bars,fmt="%.2f",padding=2,fontsize=8,color=color)
    bar.set(xticks=pos,xticklabels=["Select A\nfull","Select B\nfull","Select A\nshort","Select B\nshort"],
            ylabel="Output change per unit added to a value",ylim=(0,1.0),yticks=np.arange(0,1.01,.2))
    bar.set_title("Which past value reaches the output?",fontsize=12,color=ink)
    bar.spines[["right","top"]].set_visible(False); bar.grid(axis="y",alpha=.17);bar.set_axisbelow(True)
    bar.legend(loc="upper left",ncol=2,frameon=False,fontsize=8)
    fig.savefig(folder/"report_and_attention.png",dpi=145,facecolor="white")
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder",type=Path)
    draw(p.parse_args().folder)

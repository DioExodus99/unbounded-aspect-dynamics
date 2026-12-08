"""Plot confidence-angle shifts and the observed versus intervened 256-bit examples."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def draw(out):
    human=pd.read_csv(out/"human_pairs.tsv",sep="\t")
    sim=pd.read_csv(out/"wiring.tsv",sep="\t")
    fig,(left,right)=plt.subplots(1,2,figsize=(11,4.1),width_ratios=[1,1.3],layout="constrained")
    for ix,(task,color) in enumerate((("social","#146955"),("observe","#935017"))):
        vals=np.sort(human.loc[human.task==task,"angle_delta"])
        pos=ix+np.linspace(-.12,.12,len(vals))
        left.scatter(pos,vals,s=28,color=color,alpha=.72,zorder=3)
        left.plot([ix-.23,ix+.23],[vals.mean()]*2,color="black",lw=2,zorder=4)
    left.axhline(0,color="#68737a",lw=.8)
    left.set(xticks=[0,1],xticklabels=["Joint decision","Observe"],xlim=(-.55,1.55),
             ylabel="Change from isolated pairing (degrees)",title="Partners’ confidence distributions")
    left.set_xlabel("Each point is one pair. Black line shows the mean.")
    examples=[("Common input\nno wire",256,"none"),("Private inputs\nA sends to B",0,"A_to_B"),
              ("Private inputs\nboth send",0,"both")]
    actual=[]
    effect=[]
    for _,c,w in examples:
        df=sim[(sim.common_bits==c)&(sim.wiring==w)&(sim.width==256)]
        actual.append(100*df.agreement.mean())
        effect.append(100*df.effect_ab.mean())
    x=np.arange(len(examples))
    right.bar(x-.18,actual,width=.36,color="#405c88",label="Outputs agree")
    right.bar(x+.18,effect,width=.36,color="#c47738",label="B changes when A flips")
    right.set(xticks=x,xticklabels=[s for s,_,_ in examples],ylim=(0,110),ylabel="Bits (%)",
              title="Shared input and communication")
    right.legend(loc="upper center",bbox_to_anchor=(.5,-.18),frameon=False,ncol=2,fontsize=9)
    for ax in (left,right):
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(axis="y",alpha=.14)
        ax.set_axisbelow(True)
    fig.savefig(out/"shared_input_and_influence.png",dpi=150)
    plt.close(fig)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    draw(parser.parse_args().out)

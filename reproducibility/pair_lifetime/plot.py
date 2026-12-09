"""Plot recovery in simulations and cross-check fitted aqueous lifetimes."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parents[2]/"results/pair_lifetime"


def plot(out):
    p=pd.read_csv(out/"phases.tsv",sep="\t")
    salts=pd.read_csv(out/"aqueous_check.tsv",sep="\t")
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10.1,3.9),layout="constrained",gridspec_kw={"width_ratios":[1.3,1]})
    names=["clean","moderate","strong_mask","rotation_changes","biased_K"]
    labels=["Clean","Moderate masking","Strong masking","Rotation slows","K set 50% high"]
    for i,(model,color,label) in enumerate([("ordinary","#956334","Ordinary"),("sphere","#176a83","Sphere")]):
        vals=p.groupby("condition")[model+"_success"].mean().loc[names]*100
        ax.barh(np.arange(5)+(i-.5)*.30,vals,height=.26,color=color,label=label)
    ax.set(yticks=range(5),yticklabels=labels,xlim=(0,105),xlabel="Within a factor of two (% of all cases)")
    ax.invert_yaxis()
    ax.legend(loc="upper left",bbox_to_anchor=(0,-.19),frameon=False,ncol=2)
    ax.set_title("Known lifetimes in 1,000 simulations",loc="left",fontsize=13,weight="bold")
    ticks=np.arange(len(salts))
    for i,r in enumerate(salts.itertuples()):
        bx.plot([r.lifetime_1992_ns,r.lifetime_1995_ns],[i,i],color="#999999",lw=2)
    bx.scatter(salts.lifetime_1992_ns,ticks,s=72,facecolors="none",edgecolor="#007c70",label="1992 reconstruction",zorder=4)
    bx.scatter(salts.lifetime_1995_ns,ticks,s=26,color="#493c70",marker="x",label="1995 fit",zorder=5)
    bx.set_xscale("log")
    bx.set(yticks=ticks,yticklabels=["MgSO₄","CdSO₄","Na₂SO₄"],xlabel="Inferred mean lifetime (ns, log scale)",xlim=(1.7,220),ylim=(2.5,-.5))
    bx.legend(loc="upper left",bbox_to_anchor=(0,-.19),frameon=False,fontsize=8)
    bx.set_title("Two analyses of related data",loc="left",fontsize=13,weight="bold")
    for a in (ax,bx):
        a.spines[["left","right","top"]].set_visible(False)
        a.tick_params(axis="y",length=0)
    fig.savefig(out/"recovery.png",dpi=160,facecolor="white")
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=OUT)
    plot(p.parse_args().out)

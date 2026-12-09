"""Show every observed visit so repeated departures by one ion are visible."""
import argparse
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from verify import read
from score import ROOT


def draw(out):
    rows=read(out/"inputs"/"visits.tsv")
    fig,axes=plt.subplots(2,1,figsize=(8.7,5.7),sharex=True,layout="constrained")
    for ax,(s,title) in zip(axes,(("Na","Sodium"),("K","Potassium"))):
        group=[v for v in rows if v["species"]==s]
        ordered=sorted({v["atom_1based"] for v in group},key=lambda atom:min(int(v["first_inside"]) for v in group if v["atom_1based"]==atom))
        ax.axvspan(516*.05,983*.05,color="#ebe9f5",zorder=0)
        for v in group:
            i=ordered.index(v["atom_1based"])
            left=int(v["first_inside"])*.05
            ax.broken_barh([(left,int(v["inside_frames"])*.05)],(i-.23,.46),facecolors="#08796e")
            if v["exit_confirmed_at"]:
                ax.plot(int(v["exit_confirmed_at"])*.05,i,"o",color="#aa391a",ms=3.6,zorder=3)
        ax.set_yticks(range(len(ordered)),ordered);ax.invert_yaxis();ax.set_ylabel("Ion ID")
        ax.set_title(title,loc="left",fontsize=12,fontweight="bold")
        ax.spines[["right","top"]].set_visible(False)
    axes[-1].set_xlabel("Time from the start of each published excerpt (ns)")
    axes[-1].set_xlim(-.6,52)
    handles=[Line2D([0],[0],lw=5,color="#08796e",label="Inside the 1 nm region"),
             Line2D([0],[0],marker="o",ls="",color="#aa391a",label="Confirmed departure"),
             Line2D([0],[0],lw=7,color="#ebe9f5",label="Test checkpoint interval")]
    axes[0].legend(handles=handles,loc="lower center",bbox_to_anchor=(.52,1.07),ncol=3,fontsize=8,frameon=False)
    fig.savefig(out/"visits.png",dpi=150,metadata={"Software":"UAD channel series"});plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=ROOT/"results"/"channel_exit")
    draw(p.parse_args().out)

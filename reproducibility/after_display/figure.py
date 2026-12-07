"""Draw descriptive observer-bootstrap intervals for the masked-word comparisons."""
from pathlib import Path
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def draw(out):
    g=pd.read_csv(out/"group.tsv",sep="\t").set_index(["family","metric"])
    fig,ax=plt.subplots(figsize=(8.1,3.65),layout="constrained")
    labels=["Exact target word","Word score crediting cue-based guesses","Physical detail (position or letter case)"]
    for family,offset,color,label in [("words2",.12,"#007381","Word and position"),
                                      ("words3",-.12,"#813d72","Word and letter case")]:
        for i,metric in enumerate(["exact_gain","word_acc_gain","feat_acc_gain"]):
            row=g.loc[(family,metric)]
            m,lo,hi=100*row["mean"],100*row.low,100*row.high
            ax.errorbar(m,2-i+offset,xerr=[[m-lo],[hi-m]],fmt="o",capsize=3,color=color,
                        label=label if i==0 else None)
    ax.set_yticks([2,1,0],labels)
    ax.set_ylim(-.45,2.55)
    ax.axvline(0,color="#747474",lw=1)
    ax.set_xlabel("Change with a related spoken cue (percentage points)")
    ax.set_title("What a later spoken clue changed",loc="left",fontsize=12)
    ax.legend(loc="lower right",frameon=False,fontsize=9)
    ax.spines[["top","right","left"]].set_visible(False)
    ax.grid(axis="x",alpha=.15)
    fig.savefig(out/"word_cue_results.png",dpi=160)
    plt.close(fig)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output",type=Path)
    draw(cli.parse_args().output)

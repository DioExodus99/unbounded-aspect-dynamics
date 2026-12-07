"""Plot the published within-person and assistant comparisons."""
import argparse
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("results",type=Path)
    folder=p.parse_args().results
    d=pd.read_csv(folder/"comparisons.tsv",sep="\t")
    e=pd.read_csv(folder/"eeg_reference_check.tsv",sep="\t")
    a=pd.read_csv(folder/"assistant_by_amplitude.tsv",sep="\t")
    fig,ax=plt.subplots(2,2,figsize=(10.8,7.4),layout="constrained")
    fg="#1d3748"; accent="#08786c"; amber="#aa5420"
    for pane,first,title,labels in [(ax[0,0],673,"Word task during a reported glimpse",["Find the word","Judge letter case"]),
                                      (ax[0,1],773,"Grating tilt at matched settings",["Reported seen","Reported unseen"])]:
        data=d[d.phase.between(first,first+19)].dropna(subset=["left","right"])
        for row in data.itertuples():
            pane.plot([0,1],[row.left,row.right],color="#9eb6c1",linewidth=0.9,alpha=.72)
        pane.plot([0,1],data[["left","right"]].mean(),color=accent,linewidth=3,marker="o",label="Participant mean")
        pane.axhline(.5,color="#697b82",linestyle=":",linewidth=1)
        pane.set(xticks=[0,1],xticklabels=labels,ylim=(-.025,1.04),xlim=(-.12,1.12),ylabel="Fraction correct",title=title)
        pane.legend(frameon=False,loc="lower left")
    pane=ax[1,0]
    for key,label,col,mk in [("regional means","Left/right regional means",accent,"o"),("within-side differences","Local difference channels",amber,"s")]:
        mean=e[e.derivation==key].groupby("start_ms").seen_minus_unseen.mean()
        pane.plot([0,1,2],mean,marker=mk,color=col,label=label,linewidth=2)
    pane.axhline(0,color="#697b82",linestyle=":",linewidth=1)
    pane.set(xticks=[0,1,2],xticklabels=["−100 to 0","100 to 250","300 to 500"],xlabel="Time from target marker (ms)",
             ylabel="Seen minus unseen correlation",title="Five-person posterior EEG pilot",ylim=(-.14,.10))
    pane.legend(frameon=False,fontsize=9,loc="lower right")
    pane=ax[1,1]
    for field,label,col,mk in [("assistant_side","Correct side",accent,"o"),("assistant_tilt","Correct tilt",amber,"s")]:
        pane.plot(np.arange(5),a[field]/a["items"],label=label,color=col,marker=mk,linewidth=2)
    pane.axhline(.5,color="#697b82",linestyle=":",linewidth=1)
    pane.set(xticks=np.arange(5),xticklabels=list(a.amplitude),ylim=(0,1.09),xlabel="Added signal amplitude (gray levels)",
             ylabel="Fraction matching the key",title="One assistant, 12 images at each level")
    pane.legend(frameon=False,loc="lower right")
    for pane in ax.flat:
        pane.spines[["right","top"]].set_visible(False)
        pane.title.set_color(fg)
    fig.savefig(folder/"glimpse_results.png",dpi=155)
    plt.close(fig)


if __name__=="__main__":
    main()

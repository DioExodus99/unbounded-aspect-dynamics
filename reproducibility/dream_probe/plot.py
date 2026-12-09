"""Draw primary counts and paired cross-cohort errors from the release tables."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

OUT=Path(__file__).resolve().parents[2]/"results/dream_probe"


def draw(folder,source):
    records=pd.read_csv(source/"inventory.tsv",sep="\t").query("all_windows_finite and report < 2")
    primary=pd.read_csv(folder/"phases.tsv",sep="\t").query(
        "regime=='transfer' and endpoint=='impression_if_no_content' and training_weight=='person' and window_seconds==12 and view=='signed'").set_index("target")
    studies=("turku","oudiette")
    fig,(left,right)=plt.subplots(1,2,figsize=(10,3.1),layout="constrained",width_ratios=[1,1.3])
    for i,study in enumerate(studies):
        block=records[records.study==study]
        impression=int((block.report==1).sum())
        none=int((block.report==0).sum())
        left.barh(i,impression,color="#086a78",height=.4)
        left.barh(i,none,left=impression,color="#d8d4c6",height=.4)
        left.text(impression/2,i,str(impression),ha="center",va="center",color="white",weight="bold")
        left.text(impression+none/2,i,str(none),ha="center",va="center",weight="bold")
        r=primary.loc[study]
        for offset,model,color in [(-.11,"ordinary","#946138"),(.11,"sphere","#176494")]:
            lo,hi=r[model+"_stage_eye_low"],r[model+"_stage_eye_high"]
            right.hlines(i+offset,lo,hi,color=color,linewidth=2)
            right.scatter(r[model+"_minus_stage_eye"],i+offset,s=36,color=color,
                          label=model.capitalize() if i==0 else None,zorder=3)
    for ax in (left,right):
        ax.set_yticks([0,1],["Finland","France"])
        ax.set_ylim(1.5,-.5)
        ax.spines[["top","right","left"]].set_visible(False)
        ax.tick_params(axis="y",length=0)
    left.set_title("Reports without recalled content",loc="left",fontsize=13,weight="bold")
    left.set_xlabel("Number of reports")
    left.legend(handles=[plt.Rectangle((0,0),1,1,color="#086a78",label="Impression of dreaming"),
                         plt.Rectangle((0,0),1,1,color="#d8d4c6",label="No experience reported")],
                loc="upper left",bbox_to_anchor=(0,-.23),frameon=False,ncol=1,fontsize=8)
    right.axvline(0,color="#777777",linewidth=.9,linestyle="--")
    right.set_title("Does scalp EEG improve the forecast?",loc="left",fontsize=13,weight="bold")
    right.set_xlabel("Brier difference vs. stage/eye baseline")
    right.legend(loc="upper left",bbox_to_anchor=(0,-.23),frameon=False,ncol=2,fontsize=8)
    fig.savefig(folder/"primary.png",dpi=160,facecolor="white")
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=OUT)
    p.add_argument("--source",type=Path,default=OUT)
    a=p.parse_args()
    draw(a.out,a.source)

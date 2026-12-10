"""Draw the two prespecified gains and full-refit intervals from summary.json."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


def draw(folder):
    metrics = json.loads((folder/"summary.json").read_text())["primary"]
    keys = ["sweet_finish_to_salty_beginning","salty_beginning_to_sweet_finish"]
    labels = ["Sweet finish → salty beginning","Salty beginning → sweet finish"]
    fig, ax = plt.subplots(figsize=(8.6,2.65))
    fig.subplots_adjust(left=.35,bottom=.28,top=.76,right=.96)
    fig.suptitle("Adding a second taste report barely changed forecast error", y=.96, fontsize=14)
    ax.axvline(0, color="#5b6568", linewidth=1, linestyle="--", zorder=1)
    for y, key, color in zip([1,0], keys, ["#176d69","#8a4c29"]):
        point = metrics[key]["gain"]
        lo, hi = metrics[key]["interval"]
        ax.errorbar(point,y,xerr=[[point-lo],[hi-point]],fmt="o",color=color,capsize=5,
                    markersize=7,linewidth=2.4,zorder=2)
    ax.set_yticks([1,0], labels)
    ax.set_ylim(-.6,1.65)
    ax.set_xlim(-.011,.011)
    ax.set_xticks([-.010,-.005,0,.005,.010])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,pos: "0" if x==0 else f"{x:+.3f}"))
    ax.set_xlabel("Brier score gain (positive = lower prediction error)")
    for s in ["top","left","right"]:
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y",length=0,pad=12)
    fig.text(.025,.035,"Points are estimates. Bars show 95% intervals across 49 people for these four recipes.",fontsize=9)
    fig.savefig(folder/"directional_gains.png",dpi=160,facecolor="white")
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("results",type=Path)
    draw(p.parse_args().results)

"""Plot observed exact pose recovery under code-width and noise interventions."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def draw(out):
    data = pd.read_csv(out/"memory_summary.tsv", sep="\t")
    fits = data[data.method=="bound"].copy()
    fits["percent"] = 100*fits.pose/fits.worlds
    specs = [(fits[fits.noise_fraction==0], "width", "Code width (bits)", "Clean memory"),
             (fits[fits.width==256], "noise_fraction", "Bits flipped (%)", "256-bit memory")]
    fig, axes = plt.subplots(1,2,figsize=(9.4,4.5),layout="constrained",sharey=True)
    for ax, (subset, column, xlabel, title) in zip(axes,specs):
        values = subset.pivot(index="load", columns=column,values="percent")
        image = ax.imshow(values, vmin=0,vmax=100,cmap="viridis",aspect="auto")
        labels = values.columns if column=="width" else [f"{v*100:g}" for v in values.columns]
        ax.set(xticks=range(4), xticklabels=labels, yticks=range(4), yticklabels=values.index,
               xlabel=xlabel,title=title)
        for i,j in np.ndindex(values.shape):
            x=values.iloc[i,j]
            ax.text(j,i,f"{x:.1f}",ha="center",va="center",color="black" if x>50 else "white",fontsize=10)
    axes[0].set_ylabel("Stored observers")
    fig.colorbar(image,ax=axes,label="Exact pose recovery (%)",shrink=.88)
    fig.suptitle("How often does a memory retrieve the queried observer’s exact pose?",fontsize=14)
    fig.savefig(out/"pose_capacity.png",dpi=140)
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    draw(p.parse_args().out)

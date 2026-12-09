"""Render the model ranking and recall results from the published tables."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]


def draw(folder):
    scores = pd.read_csv(folder / "content_scores.tsv", sep="\t").query("subset == 'all' and view == 'signed'")
    bounds = pd.read_csv(folder / "experience_bounds.tsv", sep="\t").query("view == 'signed' and comparator == 'ordinary'")
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 3.8), layout="constrained")
    for ax in axes:
        ax.axvline(0, lw=1, color="0.55", linestyle="--")
        ax.spines[["top","right","left"]].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.set_xlabel("Brier score difference (sphere − ordinary)", fontsize=9)
    a, b = axes
    for i, r in enumerate(scores.itertuples()):
        a.hlines(i,r.bootstrap_low,r.bootstrap_high,lw=3,color="#226786")
        a.scatter(r.difference,i,s=45,zorder=3,color="#153444")
    a.set_yticks([0,1], ["Zhang/Wamsley","Oudiette/Lacaux"])
    a.set_ylim(1.65,-0.65)
    a.set_title("Recalled content", loc="left", weight="bold")
    a.text(0,1.02,"Paired 95% participant bootstrap intervals",transform=a.transAxes,fontsize=9)
    for i, r in enumerate(bounds.itertuples()):
        b.hlines(i,r.difference_lower,r.difference_upper,lw=3,color="#a34421")
        b.scatter([r.difference_lower,r.difference_upper],[i,i],s=16,color="#a34421")
    b.set_yticks(range(5),["All stages","Wake","N1","N2","N1 + N2"])
    b.set_ylim(4.65,-0.65)
    b.set_title("Any experience in Zhang/Wamsley", loc="left", weight="bold")
    b.text(0,1.02,"Full range across permitted label assignments",transform=b.transAxes,fontsize=9)
    for ax in axes:
        ax.title.set_position((0,1.1))
        ax.set_title(ax.get_title(loc="left"),loc="left",pad=24,weight="bold")
    fig.savefig(folder / "signed_comparisons.png", dpi=160, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "results/dream_coding")
    draw(parser.parse_args().out)

"""Draw exact constant-reading circles and the four held-out model comparisons."""

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
import pandas as pd


def figure(folder):
    fig, (globe, ax) = plt.subplots(1, 2, figsize=(10.2, 4.4), layout="constrained",
                                    gridspec_kw={"width_ratios": [1.05, 1.3]})
    dark, blue, orange = "#182D3A", "#006B72", "#A4411C"
    normal = np.array([0.66, 0.72, 0.22])
    normal /= np.linalg.norm(normal)
    right = np.cross([0, 0, 1], normal)
    right /= np.linalg.norm(right)
    up = np.cross(normal, right)
    globe.add_patch(Circle((0, 0), 1, facecolor="#F4F7F7", edgecolor="#768A91", lw=1))
    t = np.linspace(0, 2 * np.pi, 801)
    for k, color in [(-0.7, "#604B87"), (0, blue), (0.7, orange)]:
        center = np.array([0, k, k**2]) / (1 + k**2)
        radius = 1 / np.hypot(1, k)
        points = center + radius * (np.outer(np.cos(t), [1, 0, 0]) +
                                    np.outer(np.sin(t), [0, -k, 1]) * radius)
        front = points @ normal >= 0
        for keep, alpha, style in [(front, 1.0, "-"), (~front, 0.5, ":")]:
            globe.plot(np.where(keep, points @ right, np.nan), np.where(keep, points @ up, np.nan),
                       color=color, lw=2.0, ls=style, alpha=alpha, label=f"b = {k:g}" if style == "-" else None)
    pole = np.array([0, 0, 1])
    globe.scatter(pole @ right, pole @ up, s=48, facecolor="white", edgecolor=dark, zorder=5)
    globe.annotate("Excluded north pole", (pole @ right, pole @ up), xytext=(25, -17),
                   textcoords="offset points", fontsize=8, arrowprops=dict(arrowstyle="-", color=dark))
    globe.set(aspect="equal", xlim=(-1.06, 1.08), ylim=(-1.03, 1.04))
    globe.axis("off")
    globe.set_title("Circles that keep one reading fixed", fontsize=12, color=dark)
    globe.legend(loc="lower center", bbox_to_anchor=(0.5, -0.15), frameon=False, ncol=3,
                 handlelength=1.2, columnspacing=1, fontsize=8)

    scores = pd.read_csv(folder / "scores.tsv", sep="\t")
    scores = scores[scores.scale == 1].set_index(["target", "model"])
    tasks = ("word2", "word3", "bar2", "bar3")
    for i, task in enumerate(tasks):
        x = [scores.loc[(task, m), "rmse_pp"] for m in ("plane", "sphere")]
        ax.plot(x, [i, i], c="#9BAAB0", lw=2, zorder=1)
        ax.scatter(x[0], i, s=55, c=blue, zorder=2, label="Flat rigid motion" if i == 0 else None)
        ax.scatter(x[1], i, s=55, marker="D", c=orange, zorder=2,
                   label="Sphere rotation" if i == 0 else None)
        ax.annotate(f"{x[0]:.2f}", (x[0], i), xytext=(-6, -3), textcoords="offset points",
                    ha="right", fontsize=9, color=blue)
        ax.annotate(f"{x[1]:.2f}", (x[1], i), xytext=(6, -3), textcoords="offset points",
                    ha="left", fontsize=9, color=orange)
    ax.set(title="Prediction error in the other experiment", xlabel="RMSE in percentage points · lower is better",
           xlim=(6.6, 11.6), ylim=(3.65, -0.6), yticks=range(4),
           yticklabels=("Word + position", "Word + letter case", "Bars · experiment 2", "Bars · experiment 3"))
    ax.grid(axis="x", alpha=0.2)
    ax.tick_params(axis="y", length=0)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.legend(loc="lower left", frameon=False, fontsize=8, ncol=2)
    fig.savefig(folder / "circles_and_transfer.png", dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    figure(parser.parse_args().results)

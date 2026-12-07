"""Draw the two cue conditions on the sphere and compare their predicted changes."""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np

from phase1353_spherical_dne import lift, rotate


def make_figure():
    dest = Path(__file__).resolve().parents[1] / "results/phase1353_spherical_dne"
    report = json.loads((dest / "summary.json").read_text())
    models = report["comparisons"][0]["models"]
    fig, (globe, bars) = plt.subplots(1, 2, figsize=(10.5, 4.6), layout="constrained",
                                      gridspec_kw={"width_ratios": [1, 1.2]})
    dark, cyan, coral = "#172735", "#067678", "#ad471d"
    fig.suptitle("What changed after the spoken clue?", fontsize=17, fontweight="bold", color=dark)

    normal = np.array([0.50, 0.23, -0.835])
    normal /= np.linalg.norm(normal)
    right = np.cross(normal, [0, 1, 0])
    right /= np.linalg.norm(right)
    up = np.cross(right, normal)

    def stroke(points, color, width):
        front = points @ normal >= 0
        globe.plot(np.where(front, points @ right, np.nan), np.where(front, points @ up, np.nan),
                   color=color, linewidth=width)

    globe.add_patch(Circle((0, 0), 1, facecolor="#f0f6f6", edgecolor="#789598", linewidth=1.1))
    t = np.linspace(0, 2 * np.pi, 400)
    for lat in np.radians([-60, -30, 0, 30, 60]):
        stroke(np.column_stack((np.cos(lat) * np.cos(t), np.full_like(t, np.sin(lat)),
                                np.cos(lat) * np.sin(t))), "#c2d4d6", 0.8)
    for lon in np.arange(0, np.pi, np.pi / 6):
        stroke(np.column_stack((np.cos(t) * np.cos(lon), np.sin(t), np.cos(t) * np.sin(lon))),
               "#c2d4d6", 0.8)
    points = lift(np.array([report["unrelated_mean"], report["related_mean"]]), 1.0)
    path = np.vstack([rotate(points[:1], a) for a in np.linspace(-1.5, 2.4, 300)])
    stroke(path, coral, 2.1)
    for p, label, offset, color, align in zip(points, ("Unrelated clue", "Related clue"),
                                               ((-9, -18), (9, -19)), (dark, cyan), ("right", "left")):
        pt = (p @ right, p @ up)
        globe.scatter(*pt, s=65, color=color, edgecolors="white", zorder=3)
        globe.annotate(label, pt, xytext=offset, textcoords="offset points", ha=align,
                       fontsize=9, color=color, weight="bold",
                       arrowprops=dict(arrowstyle="-", color=color, lw=0.85))
    globe.set(aspect="equal", xlim=(-1.12, 1.12), ylim=(-1.02, 1.1))
    globe.axis("off")
    globe.set_title("Observed group means on the unit sphere", fontsize=11, color=dark, pad=9)
    globe.text(0.5, -0.01, "Orange curve = allowed rotations from the starting point",
               transform=globe.transAxes, ha="center", va="top", fontsize=8.4, color=coral)

    changes = [report["observed_mean_change_pp"], models["flat"]["mean_predicted_change_pp"],
               models["sphere"]["mean_predicted_change_pp"]]
    x = np.array([0.0, 1.0])
    for j, (label, c, values) in enumerate(zip(("Observed", "Flat shift", "Sphere rotation"),
                                                (cyan, "#607584", coral), changes)):
        rectangles = bars.bar(x + (j - 1) * 0.24, values, width=0.20, color=c, label=label)
        bars.bar_label(rectangles, labels=[f"{v:.1f}" for v in values], padding=4,
                       color=c, fontsize=9)
    bars.set_title("Mean change in accuracy", fontsize=11, color=dark)
    bars.set(ylabel="Percentage points", xticks=x, xticklabels=("Word identity", "Letter case"),
             ylim=(0, 24), yticks=[0, 5, 10, 15, 20])
    bars.spines[["top", "right", "left"]].set_visible(False)
    bars.grid(axis="y", alpha=0.18)
    bars.set_axisbelow(True)
    bars.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.savefig(dest / "cue_rotation.png", dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    make_figure()

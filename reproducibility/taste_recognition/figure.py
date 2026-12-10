"""Plot primary and prespecified secondary salt-recognition contrasts."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def draw(path):
    report = json.loads((path / "summary.json").read_text())["panels"]
    fig, ax = plt.subplots(figsize=(8, 3.35), layout="constrained")
    for y, (key, color) in enumerate(
        [
            ("live applicable", "#4c6479"),
            ("live dominant", "#4c6479"),
            ("recalled any", "#87382c"),
        ]
    ):
        item = report[key]
        delta = item["phases"][2]["estimate"] * 100
        lo, hi = [v * 100 for v in item["interval"]]
        ax.plot([lo, hi], [y, y], color=color, linewidth=2.8, solid_capstyle="round")
        ax.scatter(delta, y, s=75, color=color, zorder=3)
        ax.text(
            76, y, f"{delta:+.0f} pp", ha="left", va="center", fontsize=11, color=color
        )
    ax.axvline(0, color="#535353", lw=1, ls="--")
    ax.set_yticks(
        [2, 1, 0],
        [
            "Recall after tasting (29)",
            "Live dominant taste (30)",
            "Live check-all (30)",
        ],
    )
    ax.set_ylim(-0.65, 2.65)
    ax.set_xlim(-55, 99)
    ax.set_xticks(
        [-50, -25, 0, 25, 50, 75], labels=["−50", "−25", "0", "+25", "+50", "+75"]
    )
    ax.set_xlabel(
        "Recognition-group difference in salty-report contrast (percentage points)"
    )
    ax.set_title(
        "Naming salt alone and reporting salt at the start of a mixture",
        loc="left",
        weight="bold",
        pad=12,
    )
    ax.text(
        0,
        -0.34,
        "Dots show estimates. Lines show approximate 95% intervals. Rater counts in parentheses.",
        transform=ax.transAxes,
        fontsize=9,
        color="#434a51",
    )
    ax.spines[["top", "left", "right"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.savefig(path / "salt_panels.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    draw(p.parse_args().directory)

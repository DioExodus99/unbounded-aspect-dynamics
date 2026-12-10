"""Render the five frozen signal representations with participant-level uncertainty."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

directory = Path(sys.argv[1])
data = json.loads((directory/"summary.json").read_text())["median_signal_models"]
names = {"HbO": "Oxygenated hemoglobin", "HbR": "Deoxygenated hemoglobin",
         "linear_pair": "Both signals (primary)", "DNE": "UAD spherical DNE",
         "quadratic_pair": "Quadratic expansion"}
fig, ax = plt.subplots(figsize=(8.4, 3.7), layout="constrained")
ax.axvline(0, color="#64748b", linestyle="--", linewidth=1)
for i, row in enumerate(data):
    pos = len(data)-i-1
    low, high = row["ci95"]
    color = "#135d70" if row["model"] == "linear_pair" else "#536882"
    ax.plot([low, high], [pos, pos], color=color, linewidth=2)
    ax.plot(row["mse_gain"], pos, "o", color=color)
ax.set_yticks(range(5), [names[r["model"]] for r in reversed(data)])
ax.set_ylim(-0.6, 4.7)
ax.set_xlabel("Reduction in held-out mean squared error (rating points squared)")
ax.set_title("Do tasting signals improve prediction beyond context?", loc="left", weight="bold")
ax.grid(axis="x", color="#e2e8f0", linewidth=0.7)
for side in ["top", "right", "left"]:
    ax.spines[side].set_visible(False)
ax.tick_params(axis="y", length=0)
fig.savefig(directory/"model-comparison.png", dpi=155)

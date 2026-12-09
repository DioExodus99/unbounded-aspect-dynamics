"""Plot observed held-out cluster survival at the two registered sampling intervals."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

folder = Path(sys.argv[1])
with (folder/"survival.tsv").open() as stream:
    rows = list(csv.DictReader(stream,delimiter="\t"))
fig,ax = plt.subplots(figsize=(7.6,4.4),layout="constrained")
for phase,label,color in (("17165","Inspected every 1 ps","#17596a"),
                          ("17166","Inspected every 10 ps","#a44017")):
    subset = [r for r in rows if r["phase"]==phase and int(r["time_ps"])<=50]
    x = [0]+[int(r["time_ps"]) for r in subset]
    y = [1.]+[int(r["test_surviving"])/int(r["test_at_entry"]) for r in subset]
    if phase=="17165":
        ax.plot(x,y,drawstyle="steps-post",linewidth=2.2,color=color,label=label)
    else:
        ax.scatter(x[1:],y[1:],s=46,marker="o",color=color,label=label,zorder=3)
ax.set(xlim=(-.6,51),ylim=(-.02,1.03),xlabel="Time from first detection (ps)",
       ylabel="Fraction with no recorded separation")
ax.set_title("The same 224 cluster entries, checked at two speeds",loc="left",weight="bold",pad=12)
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.spines[["top","right"]].set_visible(False)
ax.grid(axis="y",alpha=.2)
ax.legend(frameon=False)
fig.savefig(folder/"cluster_survival.png",dpi=150)

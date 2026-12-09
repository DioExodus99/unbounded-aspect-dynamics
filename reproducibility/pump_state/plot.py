"""Plot the registered forecasts and independent light-response trace."""
import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import load_workbook

folder,source=map(Path,sys.argv[1:])
with (folder/"scores.tsv").open() as f:
    scores=[r for r in csv.DictReader(f,delimiter="\t") if r["endpoint"]=="return"]
wb=load_workbook(source,read_only=True,data_only=True)
raw=list(wb["Figure1"].values)[5:]
fig,axes=plt.subplots(2,1,figsize=(8,7.2),layout="constrained")
ax=axes[0]
for offset,r,color in zip((-.17,.17),scores,("#24616c","#a0502b")):
    vals=[float(r[k]) for k in ("frequency","sphere_local","sphere_full")]
    ax.bar([x+offset for x in range(3)],vals,width=.31,color=color,label="Test run "+r["test_run"])
ax.set_xticks(range(3),["Training frequency","Local sphere model","Local sphere + motor"])
ax.set_ylabel("Brier error (lower is better)")
ax.set_title("Forecasting a return within five nanoseconds",loc="left",weight="bold")
ax.legend(frameon=False)
ax=axes[1]
for c,label,col in ((0,"0 mM intracellular sodium","#a0502b"),(2,"110 mM intracellular sodium","#24616c")):
    points=[(float(r[c]),float(r[c+1])) for r in raw if r[c] is not None]
    x,y=zip(*points)
    ax.plot(x,y,lw=1,color=col,label=label)
for lo,hi in ((20,60),(120,240),(320,350)):
    ax.axvspan(lo,hi,color="#cccfcd",alpha=.22)
ax.set(xlabel="Time (ms)",ylabel="Whole-cell current (pA)")
ax.set_title("Independent light-pump experiment at 0 mV",loc="left",weight="bold")
ax.legend(frameon=False)
for ax in axes:
    ax.spines[["right","top"]].set_visible(False)
fig.savefig(folder/"forecasts_and_current.png",dpi=150)

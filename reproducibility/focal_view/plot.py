"""Illustrate the first late focal case meeting a stated partner-switch rule."""
import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from ions import geometry,CUTOFF

source,folder=map(Path,sys.argv[1:])
with (folder/"phases.tsv").open() as stream:
    cases=[r for r in csv.DictReader(stream,delimiter="\t") if r["branch"]=="ion"
           and int(r["prior_contacts"]) and int(r["any_contact"]) and not int(r["y"])]
r=min(cases,key=lambda s:(int(s["index"]),int(s["who"])))
d,ids,_=geometry(source)
distance=np.linalg.norm(d,axis=-1)
t=int(r["index"])
i=ids[0].index(int(r["who"]))
j=ids[1].index(int(r["chloride"]))
first=next(k for k in (t+1,t+2) if np.any(distance[k,i]<=CUTOFF))
other=np.argmin(distance[first,i])
assert other!=j
times=np.arange(t-3,t+3)
fig,ax=plt.subplots(figsize=(7.6,4.2),layout="constrained")
for ion,col in ((j,"#18777a"),(other,"#ab4a23")):
    shape="o" if ion==j else "s"
    ax.plot((times-t)*10,distance[times,i,ion],marker=shape,color=col,label=f"Chloride {ids[1][ion]}",lw=2)
ax.axvline(0,color="#555",ls=":",lw=1)
ax.axhline(CUTOFF,color="#363636",ls="--",label="Contact cutoff (3.48 Å)",lw=1)
ax.set_ylabel("Distance from this sodium (Å)")
ax.set_xlabel("Time from the forecast (ps)")
ax.set_title(f"Two chlorides seen from sodium {ids[0][i]}",loc="left",weight="bold")
ax.spines[["top","right"]].set_visible(False)
ax.legend(frameon=False)
fig.savefig(folder/"from_one_sodium.png",dpi=150)
with (folder/"illustrated_case.tsv").open("w") as out:
    out.write("phase\tsodium\toriginal_chloride\tother_chloride\toffset_ps\toriginal_distance_A\tother_distance_A\n")
    for k in times:
        out.write(f"{r['phase']}\t{ids[0][i]}\t{ids[1][j]}\t{ids[1][other]}\t{10*(k-t)}\t{distance[k,i,j]:.9f}\t{distance[k,i,other]:.9f}\n")

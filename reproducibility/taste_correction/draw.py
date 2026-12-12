"""Figure from the committed phase tables and DNE output."""
from pathlib import Path
import csv
import gzip
import json
import sys
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

folder=Path(sys.argv[1])
axes=json.loads((folder/"sphere.json").read_text())["axes"]
with gzip.open(folder/"choice.tsv.gz","rt") as f:
    rows={int(r["phase"]):r for r in csv.DictReader(f,delimiter="\t")}
ink,green,rust,muted="#193447","#006F68","#AF4124","#466273"
fig=plt.figure(figsize=(12.4,5.95),facecolor="white")
fig.text(.04,.926,"Why one salt comparison cannot settle the question",fontsize=21,weight="bold",color=ink)
fig.text(.04,.863,"A stronger start and a weaker finish can lead to identical choices. Matching the endings separates these two rules.",fontsize=12,color=muted)
fig.text(.04,.761,"1    Map the comparisons",fontsize=15,weight="bold",color=ink)
fig.text(.475,.761,"2    Compare the predictions",fontsize=15,weight="bold",color=ink)
left=fig.add_axes([.025,.15,.382,.55],aspect="equal")
left.axis("off")
left.set(xlim=(-1.28,1.73),ylim=(-1.15,1.32))
left.add_patch(Circle((0,0),1,facecolor="#F5F8FA",edgecolor="#CDDCE3"))
left.axhline(0,lw=.85,c="#A9BEC6")
left.axvline(0,lw=.85,c="#A9BEC6")
for idx,desc,lab in [(0,"HL vs LH",(.74,-.8)),(1,"HH vs LL",(.74,.695)),(2,"Start only",(.79,.155)),(4,"Finish only",(-.28,1.155))]:
    x,y,_=axes[idx]["sphere"]
    clr=rust if idx==0 else green if idx==2 else ink
    left.plot([0,x],[0,y],lw=2,c=clr)
    left.scatter([x],[y],s=95,color=clr,edgecolor="white",zorder=4)
    left.text(*lab,desc,fontsize=11.5,color=clr,weight="bold")
left.text(-.89,-.157,"Start axis",size=10,color=muted)
left.text(-.16,-.93,"Finish axis",ha="right",size=10,color=muted)
right=fig.add_axes([.61,.23,.335,.39])
right.set(xlim=(0,1),ylim=(-.5,3.6))
right.spines[:].set_visible(False)
right.set_xticks([0,.25,.50,.75,1],["0%","25%","50%","75%","100%"])
right.set_yticks([3,2,1,0],["HL vs LH","Start only","Finish only","HH vs LL"])
right.tick_params(length=0,pad=9,labelsize=11,colors=ink)
right.axvline(.5,ls="--",lw=1.2,color="#95AAB3")
for i in range(4):
    right.axhline(i,zorder=-1,c="#E8EDF0",lw=.8)
for col,root,label,dy,x in [(green,99445,"Stronger start",.11,.48),(rust,98845,"Weaker finish",-.11,.697)]:
    fig.text(x,.67,"●  "+label,color=col,weight="bold",size=12)
    for j,i in enumerate([0,1,2,4]):
        value=float(rows[root+i]["A"])
        right.scatter(value,3-j+dy,s=65,color=col,zorder=3)
        right.text(value+.04,3-j+dy,f"{value:.0%}",va="center",color=col,weight="bold",size=10)
fig.text(.04,.074,"Spherical DNE projected onto X and Y. Each axis-only point\nrepresents two comparisons with the other slot fixed.",fontsize=10.1,color=muted,va="center")
fig.text(.475,.074,"Modeled chance of picking the first named profile or the one with the higher\nchanged slot. H and L mean high and low. No participant data.",fontsize=10.1,color=muted,va="center")
fig.savefig(folder/"design.png",dpi=145)

"""Display planned inputs, model dependence and separate equivalence gates."""
from pathlib import Path
import csv
import gzip
import sys
import numpy as np
import matplotlib.pyplot as plt
from inputs import OUT

folder=Path(sys.argv[1])/OUT
teal="#00786B"
rust="#B24424"
ink="#162F42"
grey="#4E6572"


def prep(ax):
    ax.spines[:].set_visible(False)
    ax.grid(axis="y",color="#DEE7EB",lw=.8)
    ax.tick_params(colors=grey,length=0,pad=6,labelsize=10)
    ax.set_axisbelow(True)


fig=plt.figure(figsize=(12,5.45),facecolor="white")
fig.text(.04,.915,"Same amount, different order",color=ink,fontsize=22,weight="bold")
fig.text(.04,.841,"Each four-step sequence averages 1.0. The smaller second pair is meant to cancel what lingers from the first.",color=grey,fontsize=12)
a=fig.add_axes([.08,.265,.36,.40])
b=fig.add_axes([.57,.265,.38,.40])
for ax in [a,b]:
    prep(ax)
fig.text(.045,.727,"Two proposed concentration profiles",size=14,color=ink,weight="bold")
fig.text(.55,.727,"Signal left after step four",size=14,color=ink,weight="bold")
a.set(ylim=(.6,1.4),xticks=[.5,1.5,2.5,3.5],xticklabels=[1,2,3,4],yticks=[.7,.85,1,1.15,1.3],xlim=(0,4))
for sign,col in [(1,teal),(-1,rust)]:
    y=1+sign*.3*np.array([1,-1,-.25,.25])
    a.stairs(y,np.arange(5),baseline=None,color=col,lw=3,linestyle="-" if sign>0 else "--")
a.set_xlabel("Step in the sequence",labelpad=6,color=grey)
r=np.linspace(.10,.90,801)
b.plot(r,.3*(1-r)**2*r*r,color=grey,lw=2.5,ls="--")
b.plot(r,.3*(1-r)**2*abs(.25-r*r),color=teal,lw=3)
b.scatter([.5],[0],s=45,color=teal,zorder=4)
b.annotate("Zero at the assumed carry",xy=(.5,0),xytext=(.38,.041),fontsize=10,color=ink,
           arrowprops=dict(arrowstyle="->",color=ink))
b.set(xlim=(.08,.92),ylim=(-.003,.062),xticks=[.1,.3,.5,.7,.9],yticks=[0,.02,.04,.06])
b.set_xlabel("Fraction carried into the next step",labelpad=6,color=grey)
fig.text(.07,.112,"High first",color=teal,size=11,weight="bold")
fig.text(.21,.112,"Low first (dashed)",color=rust,size=11,weight="bold")
fig.text(.57,.112,"With correction",color=teal,size=11,weight="bold")
fig.text(.726,.112,"Simple pair (dashed)",color=grey,size=11,weight="bold")
fig.text(.04,.035,"Illustration in relative units, with one linear filter. A wrong calibration can increase residue. No human or device measurements.",color=grey,fontsize=10)
fig.savefig(folder/"pulses.png",dpi=145)
plt.close(fig)

allrows=[]
for part in (1,2):
    with gzip.open(folder/f"decision_{part}.tsv.gz","rt") as f:
        allrows.extend(csv.DictReader(f,delimiter="\t"))
ns=[24,48,96,192,384]
rows=[r for r in allrows if r["setting"] in [f"[{n},0.6,0.5,0.1,0]" for n in ns]]
fig=plt.figure(figsize=(10.8,5.55),facecolor="white")
fig.text(.04,.918,"A quiet control can still be inconclusive",fontsize=21,weight="bold",color=ink)
fig.text(.04,.84,"Suppose exactly half the population would choose each ending. How often would each test pass?",fontsize=12,color=grey)
ax=fig.add_axes([.082,.244,.89,.457])
prep(ax)
for i,(field,col) in enumerate([("B",rust),("A",teal)]):
    x=np.arange(5)+(-.18 if i==0 else .18)
    h=np.array([float(z[field]) for z in rows[1::10]])*100
    ax.bar(x,h,width=.325,color=col)
    for xx,hh in zip(x,h):
        ax.text(xx,hh+2,f"{hh:.1f}%",ha="center",fontsize=10,color=ink)
ax.set(ylim=(0,115),xticks=range(5),xticklabels=ns,yticks=[0,25,50,75,100],yticklabels=["0%","25%","50%","75%","100%"])
ax.set_xlabel("Independent choices in the control",labelpad=7,color=grey)
fig.text(.09,.742,"No significant difference",size=11,weight="bold",color=rust)
fig.text(.47,.742,"Evidence of equivalence within ±10 points",size=11,weight="bold",color=teal)
fig.text(.04,.052,"Exact binomial model, complete responses and no label errors. The example margin needs a scientific justification.",size=10,color=grey)
fig.savefig(folder/"control.png",dpi=145)

"""Plot the four matched-mass input programs. Requires Matplotlib."""
import sys
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

path = Path(sys.argv[1])
cases = json.loads((path/"cases.json").read_text())
illustrations = [c for c in cases.values() if c.get("amplitude")==.3 and
                 c["persistence"]==0 and c["offset"]==0]
assert len(illustrations)==4
ink, teal, red = "#192F42","#00766D","#B54C28"
fig, ax = plt.subplots(4,1,figsize=(10.8,6.3))
fig.subplots_adjust(left=.23,right=.962,bottom=.115,top=.783,hspace=.18)
fig.text(.035,.934,"Four ways to deliver the same total salt",size=21,weight="bold",color=ink)
fig.text(.036,.879,"Planned concentrations only. The middle of the sip lets us vary the start and finish separately.",size=12,color=ink)
fig.text(.038,.815,"Sample A",size=11,color=teal,weight="bold")
fig.text(.123,.815,"Sample B",size=11,color=red,weight="bold")
for x,name in zip([1,4,7],["Start","Middle","Finish"]):
    fig.text(.23+.732*x/8,.815,name,size=11,color=ink,ha="center",weight="bold")
labels=["Lower finish","Equal finish","Higher finish","Starts match"]
for i,(c,axis) in enumerate(zip(illustrations,ax)):
    axis.set_xlim(0,8)
    axis.set_ylim(.50,1.5)
    axis.axvspan(0,2,color="#EAF5F2")
    axis.axvspan(2,6,color="#F3F5F8")
    axis.axvspan(6,8,color="#FCF0E9")
    for xx in [2,6]:
        axis.axvline(xx,color="white",lw=3)
    axis.text(-.265,.52,labels[i],transform=axis.transAxes,color=ink,weight="bold",size=13,va="center")
    axis.set_yticks([.7,1,1.3],["0.7","1.0","1.3"])
    axis.tick_params(axis="y",length=0,pad=6,colors=ink,labelsize=9)
    axis.set_xticks([])
    axis.spines[:].set_visible(False)
    for multiplier,clr,pattern in [(1,teal,"solid"),(-1,red,(0,(4,2.2)))]:
        y = 1+multiplier*.3*np.array(c["signs"])
        axis.stairs(y,np.arange(9),baseline=None,color=clr,lw=2.6,linestyle=pattern)
fig.text(.035,.043,"Each step lasts one time unit. Both sips average 1.0 at constant flow. Dashed and solid lines overlap where equal.",color=ink,size=10)
fig.savefig(path/"schedules.png",dpi=146,facecolor="white")

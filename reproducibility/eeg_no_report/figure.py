"""Plot the fixed ERP contrasts for the later 25 participants."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd

out=Path(__file__).resolve().parents[2]/"results/eeg_no_report"
data=pd.read_csv(out/"curves.tsv",sep="\t").query('cohort=="later_25"')
fig,axes=plt.subplots(1,3,figsize=(10.7,4.35),sharex=True,sharey=True)
fig.subplots_adjust(top=.74,bottom=.24,left=.085,right=.975,wspace=.19)
colors={"report":"#995327","no_report":"#14638A"}
styles={"report":"--","no_report":"-"}
for ax,(name,window) in zip(axes,[("P1","100–140 ms"),("N2","250–290 ms"),("P3b","300–500 ms")]):
    for task,shift in (("report",-.7),("no_report",.7)):
        tab=data[(data.component==name)&(data.task_or_endpoint==task)]
        ax.errorbar(tab.delay_ms+shift,tab["mean"],yerr=[tab["mean"]-tab.lo95,tab.hi95-tab["mean"]],
                    color=colors[task],ls=styles[task],marker="o",ms=4,capsize=2,lw=1.7,elinewidth=.9)
    ax.axhline(0,color="#929ba1",lw=.8)
    ax.set_xticks([17,33,50,67,83])
    ax.set_title(f"{name}   {window}",loc="left",fontsize=11,fontweight="bold")
    ax.grid(axis="y",color="#e5e9eb",linewidth=.65)
    ax.set_axisbelow(True)
    ax.spines[["top","right"]].set_visible(False)
    ax.spines[["bottom","left"]].set_color("#999999")
axes[0].set_ylabel("Mean EEG voltage (µV)")
fig.text(.085,.94,"How the response to a masked face changes with the task",fontsize=15,fontweight="bold")
handles=[Line2D([0],[0],color=colors[t],ls=styles[t],marker="o",lw=1.7,ms=4) for t in colors]
fig.legend(handles,["Report seeing the face","Watch for a green ring"],loc="upper left",bbox_to_anchor=(.08,.91),frameon=False,ncol=2)
fig.text(.50,.116,"Time from face onset to mask onset (ms)",ha="center",fontsize=10)
fig.text(.085,.035,"Later 25 participants. Bars show pointwise 95% intervals across participants. Mask-only responses are subtracted.",fontsize=9,color="#51565a")
fig.savefig(out/"report_and_no_report.png",dpi=170,facecolor="white")

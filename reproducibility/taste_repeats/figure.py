"""Plot the salt program and the observed period reports on separate axes."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

from data import PROGRAMS, RECIPES, profiles, programs, workbook


def draw(input_file, output):
    sheets=workbook(input_file)
    courses=programs(sheets["Stimuli"])
    methods,_=profiles(sheets)
    a=methods[0][1]
    with plt.rc_context({"font.family":"DejaVu Sans","font.size":11,"axes.spines.top":False,"axes.spines.right":False}):
        fig,(left,right)=plt.subplots(1,2,figsize=(9.5,3.6),gridspec_kw={"width_ratios":[1,1.35]})
        fig.subplots_adjust(left=.09,right=.98,bottom=.24,top=.78,wspace=.25)
        y=np.arange(4,0,-1)
        for pos,r in zip(y,RECIPES):
            salt=courses[r][:,0]
            left.hlines(pos,0,30,color="#cbd5df",lw=1)
            for i,v in enumerate(salt):
                if v>0:
                    left.plot([i,i+1],[pos,pos],color="#215a83",lw=5,solid_capstyle="butt")
            idx=[PROGRAMS.index(r),PROGRAMS.index(r+"_2")]
            begin,_,finish=a[:,idx,0,:].mean(axis=(0,1))*100
            right.plot([begin,finish],[pos,pos],color="#a3adba",lw=2,zorder=0)
            right.scatter(begin,pos,color="#a54428",s=52,label="Beginning" if pos==4 else None)
            right.scatter(finish,pos,color="#176949",s=52,label="Finish" if pos==4 else None)
            right.text(finish+2,pos,f"{finish:.0f}%",va="center",fontsize=10)
        left.set(xlim=(0,30),xticks=[0,10,20,30],ylim=(.5,4.5),yticks=y,yticklabels=RECIPES,xlabel="Seconds in the 30-second program")
        left.set_title("When salt was delivered",loc="left",fontweight="bold")
        right.set(xlim=(0,100),ylim=(.5,4.5),yticks=[],xticks=[0,25,50,75,100],xlabel="Share of tastings with a salty report")
        right.xaxis.set_major_formatter(PercentFormatter(100,decimals=0))
        right.set_title("When people said it tasted salty",loc="left",fontweight="bold")
        right.legend(loc="lower left",bbox_to_anchor=(0,1.14),ncol=2,frameon=False)
        fig.text(.09,.03,"49 people tasted each program twice. Beginning and finish were described from memory.",fontsize=10,color="#455565")
        fig.savefig(output,dpi=155,bbox_inches="tight",facecolor="white")
        plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("workbook",type=Path)
    p.add_argument("output",type=Path)
    args=p.parse_args()
    draw(args.workbook,args.output)

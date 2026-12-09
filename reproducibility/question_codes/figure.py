"""Draw the sharp three-record circular counterexample."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def draw(path):
    fig,ax = plt.subplots(figsize=(5.7,4.6),layout="constrained")
    for center,label,color in [(0,"A","#126b70"),(120,"B","#ab531c"),(240,"C","#655297")]:
        theta = np.radians(np.linspace(center-60,center+60,181))
        ax.plot(np.cos(theta),np.sin(theta),lw=9,color=color,solid_capstyle="butt")
        x,y = np.cos(np.radians(center)),np.sin(np.radians(center))
        ax.text(.75*x,.75*y,label,color=color,fontweight="bold",fontsize=15,ha="center",va="center")
    for angle,pair in ((60,"A and B"),(180,"B and C"),(300,"C and A")):
        x,y = np.cos(np.radians(angle)),np.sin(np.radians(angle))
        ax.scatter(x,y,s=52,color="#242424",zorder=5)
        ax.text(1.19*x,1.14*y,f"{angle}°\n{pair}",ha="right" if x<0 else "left",va="center",fontsize=10)
    ax.set_title("Three directions with a ±60° tolerance",fontsize=14,fontweight="bold")
    ax.set(aspect="equal",xlim=(-1.7,1.5),ylim=(-1.23,1.23))
    ax.axis("off")
    fig.savefig(path,dpi=150)
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("output",type=Path)
    draw(p.parse_args().output)

"""Two different questions: reaching a target size and detecting ancestry."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


def plot(path,dynamics,simulation):
    fig,axes=plt.subplots(1,2,figsize=(10.4,4.5),layout="constrained")
    ax,other=axes
    rows=[r for r in dynamics if r["inventory"]==128 and r["seed_size"]==4]
    for field,title,col,marker in (("seeded","Released fragment","#146b72","o"),
                                   ("dispersed","Fully dispersed","#ad5226","s")):
        ax.plot([r["strength"] for r in rows],[r[field] for r in rows],
                label=title,marker=marker,color=col,lw=2)
    ax.set_xscale("log",base=2)
    ax.set_xticks([.5,1,2,4],labels=["0.5","1","2","4"])
    ax.set(xlabel="Attachment strength (model units)",ylabel="Chance of reaching size 64",
           title="Can a second cluster grow?")
    ax.legend(frameon=False,loc="upper left")
    depths=[4,16,64,256]
    for field,title,col,marker in (("root","Tag measured and calibrated","#146b72","o"),
                                   ("fixed_root","One calibration for all","#ad5226","s")):
        rates=[]
        for n in depths:
            xs=[r[field] for r in simulation if r["depth"]==n]
            rates.append(sum(xs)/len(xs))
        other.plot(depths,rates,marker=marker,color=col,lw=2,label=title)
    other.axhline(.25,color="#666666",ls=":",label="Unlabeled movie")
    other.set_xscale("log",base=4)
    other.set_xticks(depths,labels=[str(n) for n in depths])
    other.set(xlabel="Number of terminal ions sampled",ylabel="Mechanisms correctly identified",
              title="Can a tracer identify material turnover?")
    other.legend(frameon=False,loc="lower right",fontsize=8)
    for axis in axes:
        axis.set_ylim(-.025,1.025)
        axis.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
        axis.grid(axis="y",alpha=.18)
        axis.spines[["top","right"]].set_visible(False)
    fig.savefig(path,dpi=145,metadata={"Software":"UAD growth series"})
    plt.close(fig)

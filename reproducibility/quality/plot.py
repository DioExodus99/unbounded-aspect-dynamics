"""Plot the clean exchange sensitivity of the fixed pooled decisions."""
from model import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
x,y=np.loadtxt(OUT/'thresholds.tsv',skiprows=1,dtype=int).T
assert (np.diff(y)<=0).all() and y[25]==85419647 and y[50]==45695419 and y[100]==29461
ink='#133b3c';green='#007769';orange='#af4728';bg='#f8f8f3'
fig,ax=plt.subplots(figsize=(10.5,5.5),facecolor=bg)
fig.subplots_adjust(left=.094,right=.955,top=.76,bottom=.245)
ax.set_facecolor(bg)
ax.set(xlim=(0,100),ylim=(0,95),xticks=range(0,101,25),yticks=[0,20,40,60,80])
ax.xaxis.set_major_formatter(PercentFormatter(100))
ax.tick_params(colors=ink,labelsize=11,length=0,pad=8)
ax.spines[:].set_visible(False)
ax.grid(axis='y',color='#d0dfd9',zorder=0)
ax.fill_between(x,0,y/1e6,color='#c6e7db',alpha=.8)
ax.plot(x,y/1e6,lw=2.7,color=green)
for j,x0,y0,t in [(25,25,92,'85.42 million'),(50,60,55,'45.70 million'),(100,90,15,'29,461')]:
    ax.scatter(j,y[j]/1e6,s=52,color=orange,zorder=10,clip_on=False)
    ax.annotate(t,(j,y[j]/1e6),(x0,y0),ha='center',fontsize=11,weight='bold',color=ink,arrowprops=dict(arrowstyle='-',color=orange,shrinkA=2,shrinkB=6))
fig.text(.055,.91,'When the warning changes meaning, gains disappear',color=ink,fontsize=20,fontfamily='DejaVu Serif')
fig.text(.055,.835,'Initial pooled successes that still match or beat the uncorrected vote, in millions of settings',color=ink,fontsize=12)
ax.set_xlabel('Share of clean cases exchanged between quiet and flagged groups',color=ink,labelpad=10,fontsize=11)
fig.text(.055,.045,'UAD   /   SIMULATION      The rule is fixed. Half exchange erases the warning signal. Full exchange reverses it.',color='#405f60',fontsize=10)
fig.savefig(OUT/'exchange.png',dpi=150)

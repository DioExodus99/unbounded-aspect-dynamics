"""A visual guide to independent direction calibration in the millionth design."""
from model import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

_,_,e,_=experiment(9,[4795])
t=e[0,5,2]
minimum=bounds(e)[0]
assert abs(t-.785)<1e-12
fig,ax=plt.subplots(figsize=(9,4.95))
fig.patch.set_facecolor('#faf9f4')
fig.subplots_adjust(left=.12,right=.91,bottom=.235,top=.73)
ax.set_facecolor('#faf9f4')
fig.text(.05,.9,'How much must we know about the signal?',fontsize=18,fontweight='bold',color='#182f3b')
fig.text(.05,.817,'Phase 1,000,000   /   Simulated accuracy when neither later answer is available',color='#435d65',fontsize=11)
ax.set_xlim(-.8,101);ax.set_ylim(15,85)
ax.axhline(50,ls='--',color='#677980',lw=1)
ax.plot([0,50],[100*(1-t),50],color='#b54a2e',lw=3)
ax.plot([50,100],[50,100*t],color='#086656',lw=3)
ax.vlines(minimum*100,15,60,color='#59638d',linestyle=':')
for x,y,text,dx,dy,align in [(0,21.5,'21.5%  Reversed',4,32,'left'),(50,50,'50%  Chance',-5,11,'right'),
         (minimum*100,60,'60%  Target',7,-16,'left'),(100,78.5,'78.5%  Correct',-2,-42,'right')]:
    ax.plot([x],[y],'o',ms=7,color='#163748')
    ax.annotate(text,(x,y),textcoords='offset points',xytext=(dx,dy),ha=align,color='#163748',weight='bold',fontsize=10)
ax.set_xticks([0,25,50,67.54,100],['0%','25%','50%','67.54%','100%'])
ax.set_yticks([20,35,50,65,80],[str(i)+'%' for i in (20,35,50,65,80)])
ax.tick_params(length=0,pad=6,colors='#48616a')
ax.spines[:].set_visible(False)
ax.set_ylabel('Expected accuracy',color='#26444b')
ax.set_xlabel('Chance of picking the right direction',labelpad=9,color='#26444b')
fig.text(.5,.04,'The calculation assumes an independent check. Its reliability in people is unknown.',ha='center',fontsize=10,color='#465b61')
fig.savefig(OUT/'direction.png',dpi=155)

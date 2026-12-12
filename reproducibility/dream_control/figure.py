"""Visualize published means separately from the inferred paired count."""
import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
p=Path(sys.argv[1])/'results/dream_control'
a=pd.read_csv(p/'ratings.tsv',sep='\t').set_index('component')
lower=pd.read_csv(p/'crossing.tsv',sep='\t').iloc[1]
navy='#163348'
teal='#007766'
purple='#6941A1'
fig=plt.figure(figsize=(10,5.55),facecolor='white')
fig.text(.048,.914,'Planning and acting changed in opposite directions',color=navy,size=18,weight='bold')
fig.text(.048,.849,'Ten frequent lucid dreamers rated their own abilities on a scale from 1 to 4.',size=12,color=navy)
ax=fig.add_axes([.305,.324,.634,.462])
ax.set(xlim=(.93,4.07),ylim=(-.55,1.57))
for x in range(1,5):
    ax.axvline(x,color='#DADFE3',lw=1.2)
for y,key,label in [(1,'planning','Making a plan'),(0,'enactment','Carrying it out')]:
    w,l=a.loc[key,['waking','lucid']]
    ax.plot([w,l],[y,y],color='#ABBCC6',lw=3,zorder=2)
    ax.text(.81,y,label,ha='right',va='center',fontsize=12.6,weight='bold',color=navy)
    for v,state,color in [(w,'Awake',teal),(l,'Lucid',purple)]:
        ax.scatter(v,y,s=130,color=color,ec='white',lw=1.5,zorder=3)
        ax.text(v,y+.195,f'{state}  {v:.2f}',color=color,ha='center',weight='bold',fontsize=11.5)
ax.set_xticks([1,2,3,4],['1   Not at all','2','3','4   Fully'])
ax.tick_params(length=0,labelsize=10,colors=navy,pad=2)
ax.set_yticks([])
ax.spines[:].set_visible(False)
fig.add_artist(Rectangle((.045,.108),.91,.126,facecolor='#ECF3F3',transform=fig.transFigure))
fig.text(.067,.151,f"At least {lower.min_both} of 10",weight='bold',size=15,color=teal)
fig.text(.30,.185,'must have rated themselves in both directions, assuming the',size=11,color=navy)
fig.text(.30,.139,'published paired test statistics are accurate to the stated precision.',size=11,color=navy)
fig.text(.05,.042,'Source  ·  Dresler et al., Table 1 and paired comparisons. Dots show group means. The count is a UAD lower bound.',size=9.5,color=navy)
fig.savefig(p/'ratings.png',dpi=150)

"""Plot the fixed cross-task comparison. No optimization over phase results."""
import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

out=Path(sys.argv[1])/'results/ion_trigger'
d=pd.read_csv(out/'ordering.tsv',sep='\t')
rows=d.query("train=='face' and test=='ring' and sample=='first15'").set_index('comparison')
fig=plt.figure(figsize=(10.5,5.2),facecolor='white')
ax=fig.add_axes([.36,.22,.54,.58])
navy,teal='#142d46','#007567'
fig.text(.04,.911,'Can the EEG tell two mask delays apart?',fontsize=19,weight='bold',color=navy)
fig.text(.04,.841,'Learn from 15 people reporting faces. Test on 25 others watching for a ring.',fontsize=12,color=navy)
labels=['Early response  ·  P1','Middle response  ·  N2','Late response  ·  P3b','All three windows',
        'N2 across all 14 sensors','N2 after subtracting the mean']
ax.set(xlim=(0,1.09),ylim=(-.65,6.1))
ax.axvline(.5,ls='--',lw=1.2,color='#7b8794')
ax.axhline(1.5,color='#dae1e6')
for y,j,label in zip([5.5,4.5,3.5,2.5,.7,-.3],['P1','N2','P3b','all','full','shape'],labels):
    x=rows.loc[j]
    color=teal if y>1.5 else '#944a2d'
    ax.text(-.04,y,label,ha='right',va='center',color=navy,fontsize=11,clip_on=False)
    ax.plot([x.exact_low,x.exact_high],[y,y],lw=2,color=color)
    ax.scatter(x.correct/25,y,color=color,s=68,zorder=3,edgecolor='white',lw=.8)
    ax.text(1.04,y,f'{int(x.correct)} / 25',ha='left',va='center',color=color,weight='bold',fontsize=11)
ax.set_xticks([0,.25,.5,.75,1],['0%','25%','50% chance','75%','100%'])
ax.set_yticks([])
ax.spines[:].set_visible(False)
ax.tick_params(length=0,colors=navy,labelsize=10,pad=8)
fig.text(.04,.071,'Dots show the share of people whose 33 ms and 67 ms condition averages were ordered correctly.',size=10,color=navy)
fig.text(.04,.027,'Lines show pointwise 95% binomial intervals. No one rated face visibility in the ring task.',size=10,color=navy)
fig.savefig(out/'ordering.png',dpi=150)

"""Averages of finite-support expectations, no Monte Carlo variability."""
from analysis import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
with (OUT/'population.tsv').open() as fh:
    series={r['condition']:r for r in csv.DictReader(fh,delimiter='\t') if r['IDs']=='report_pair'}
fig,ax=plt.subplots(figsize=(9.6,4.4))
fig.subplots_adjust(left=.24,right=.96,top=.73,bottom=.24)
fig.text(.04,.905,'When does a missing answer become misleading?',fontsize=18,fontweight='bold',color='#132f38')
fig.text(.04,.82,'Expected accuracy across 200,000 designs with reporting as one possible cause',fontsize=12,color='#344b52')
ax.axvline(50,color='#65777c',lw=1,ls='--',zorder=1)
for m,(field,color,label) in enumerate([('joint','#086658','Use answer and availability'),('conditional','#55529b','Use answer content only')]):
    v=[float(series[key][field]) for key in ['nominal','reversed']]
    y=np.array([1,0])+.17-.34*m
    ax.barh(y,v,height=.26,color=color,label=label,zorder=2)
    for value,yy in zip(v,y): ax.text(value+1,yy,f'{value:.1f}%',va='center',fontsize=11,color=color,weight='bold')
ax.set_yticks([1,0],['Original pattern','Reversed pattern'],fontsize=12)
ax.set_xlim(0,104)
ax.set_xticks([0,25,50,75,100],['0','25','50 · chance','75','100%'])
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=6,colors='#233944')
fig.legend(loc='lower center',ncol=2,bbox_to_anchor=(.50,.06),frameon=False,fontsize=11)
fig.text(.50,.024,'Simulated causes only. The scoring rules stay fixed while the two causes swap response rates.',ha='center',color='#465b61',fontsize=10)
fig.savefig(OUT/'reversal.png',dpi=155)

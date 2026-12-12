"""Illustrate primary decisions under fixed 75% sensitivity."""
from model import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
with (OUT/'monitors.tsv').open() as src:
    data=[r for r in csv.DictReader(src,delimiter='\t') if r['rule']=='joint sphere' and float(r['sensitivity'])==.75]
ink='#162f3e'
fig=plt.figure(figsize=(10,5.3),facecolor='#fbfaf6')
fig.text(.05,.91,'UAD     /     MODEL CHECK                                  5,000,000 SETTINGS PER ROW',fontsize=10,weight='bold',color='#166859')
fig.text(.05,.805,'Even rare false alarms broke the guarantee',fontsize=22,color=ink,fontfamily='DejaVu Serif')
fig.text(.05,.732,'The warning caught 75% of shared faults. Each row changes how often it rang by mistake.',color=ink,fontsize=11)
ax=fig.add_axes([.20,.185,.735,.414],facecolor='none')
ax.set(xlim=(0,75),ylim=(-.55,3.55))
for k in [0,20,40,60]:
    ax.axvline(k,color='#dde2df',lw=1,zorder=-1)
for i,r in enumerate(data):
    y=3-i
    ax.text(-1.9,y,f"{float(r['false_rate'])*100:g}%",ha='right',va='center',fontsize=12,color=ink)
    for key,offset,col in [('wins_pattern',.17,'#166859'),('pass',-.17,'#ab4e28')]:
        a=100*int(r[key])/int(r['designs'])
        ax.barh([y+offset],[a],color=col,height=.265)
        ax.text(a+.8,y+offset,f"{a:.2f}%" if a else '0%',va='center',weight='bold',color=col,fontsize=10)
ax.set_axis_off()
for loc,message,color in [(.047,'False alarms',ink),(.20,'Improved over disagreement alone','#166859'),(.61,'Passed all primary checks','#ab4e28')]:
    fig.text(loc,.635,message,fontsize=10,color=color,weight='bold')
fig.text(.05,.100,'Passing required a gain of at least one point over both baselines and ≥90% coverage,',color=ink,fontsize=10.6)
fig.text(.05,.054,'with no accuracy loss against the separate vote when faults became rare or disappeared.',color=ink,fontsize=10.6)
fig.savefig(OUT/'warning.png',dpi=165)

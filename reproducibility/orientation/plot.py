"""Fixed example and independent training-set sensitivity. No participant identifiers."""
from model import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def main():
    f,i=divmod(6000000-FIRST,100000)
    w=profiles(f,i);e,c=metrics(w,decisions(w[:,0]))
    e=e[0]
    d=specs(f,i)[1]
    gain=e[0,6]-e[0,0]
    loss=e[1,0]-e[1,6]
    cut=loss/(gain+loss)
    fig,ax=plt.subplots(figsize=(9,4.9))
    fig.patch.set_facecolor('#f8f8f3')
    fig.subplots_adjust(left=.13,right=.76,bottom=.25,top=.74)
    ax.set_facecolor('#f8f8f3')
    fig.text(.055,.9,'A correction can hurt when the error disappears',fontsize=17,fontweight='bold',color='#14333c')
    fig.text(.055,.815,'Phase 6,000,000    /    Simulated accuracy as the shared failure rate changes',fontsize=11,color='#445964')
    ax.axvline(cut*d*100,ls=':',color='#657d83')
    for m,color,label,y in [(0,'#595298','Separate',-.05),(6,'#096856','Symmetric',.02)]:
        v=e[[1,0],m]*100
        ax.plot([0,d*100],v,'o-',color=color,lw=2.8)
        ax.text(32.2,v[1]+y,label+f'  {v[1]:.1f}%',ha='left',va='center',fontsize=11,weight='bold',color=color)
        ax.annotate(f'{v[0]:.1f}%',(0,v[0]),xytext=(7,7 if not m else -15),textcoords='offset points',color=color,weight='bold')
    ax.set_xlim(-.8,d*100+1)
    ax.set_ylim(57,77)
    ax.set_xticks([0,d*cut*100,20,d*100],['0%',f'{d*cut*100:.2f}%','20%',f'{d*100:.2f}%'])
    ax.set_yticks([60,65,70,75],[str(v)+'%' for v in [60,65,70,75]])
    ax.text(d*cut*100+.5,74,'Break-even point',fontsize=10,color='#455d63')
    ax.spines[:].set_visible(False)
    ax.tick_params(colors='#334c5b',length=0,pad=6)
    ax.set_xlabel('Chance that local 3 and the separate reference flip together',labelpad=11,color='#26444b')
    ax.set_ylabel('Expected accuracy',color='#26444b')
    fig.text(.055,.04,'The decision rules stay fixed. No biological measurement is assigned this failure rate.',fontsize=10,color='#455d63')
    fig.savefig(OUT/'transfer.png',dpi=155)
if __name__=='__main__':main()

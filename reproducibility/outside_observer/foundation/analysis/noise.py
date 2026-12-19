"""Freeze the exact 131 checks, then relax precision or the temporal assumption.
The tolerances describe compatible readings around the archive, without drawing noise."""
from paths import read,write,summary,math
def main():
    records=read('phases.tsv')
    schedule=read('schedule.csv')
    out=[]
    for cap in (8,12,16,24):
        states=[(n,w,(w+.5)/(n+1)) for n in range(cap+1) for w in range(n+1)]
        for rate in [3,4]:
            for error in [0,.001,.005,.01,.02,.05]:
                resolved=static=history=covered=with_all=0
                for name in ['5','35']:
                    data=[r for r in records if r['run']==name]
                    at={int(s['selected_ns']):int(s['revealed_total']) for s in schedule if s['run']==name}
                    time=[int(r['time_ns']) for r in data]
                    fraction=[math.sin(float(r['dne_x'])/(1-float(r['dne_z'])))**2 for r in data]
                    options=[[(n,w) for n,w,f in states if abs(f-q)<=error+1e-9] for q in fraction]
                    static+=sum(len(row)==1 for row in options)
                    tot=[sorted(set(n for n,w in row)) for row in options]
                    _,supp=summary(time,tot,rate)
                    history+=sum(sum(n in st for n,w in row)==1 for row,st in zip(options,supp))
                    masked=[[at[t]] if t in at else ns for t,ns in zip(time,tot)]
                    assert all(masked[i][0] in tot[i] for i in range(len(tot)))
                    _,after=summary(time,masked,rate)
                    for row,s,r in zip(options,after,data):
                        w=int(r['water']); n=w+int(r['protein'])
                        good=[(j,k) for j,k in row if j in s]
                        covered+=int((n,w) in good)
                        resolved+=int(len(good)==1)
                        with_all+=int(sum(j==n for j,k in row)==1)
                assert covered==1000 and static<=history<=resolved<=with_all
                if cap==12 and rate==3 and error==0:assert (static,history,resolved)==(709,809,1000)
                out.append([cap,rate,error,static,history,resolved,with_all,covered])
    write('schedule_stress.csv','cap rate radius static history fixed_131 all_totals covered',out)
    print(len(out),'sensitivity checks passed.')
if __name__=='__main__':main()

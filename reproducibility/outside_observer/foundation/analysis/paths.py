"""Independent audit of the retrospective schedule and a one-pass variant.
Use rational q reconstructed from x,z to within the already stated tolerance.
Count full allowed paths rather than treating time points as independent."""
from fractions import Fraction
from pathlib import Path
from collections import defaultdict
import csv,math
root=Path(__file__).resolve().parents[1]
source=root/'empirical'
def read(n):
    with (source/n).open() as f:return list(csv.DictReader(f,delimiter='\t' if n.endswith('tsv') else ','))
def write(n,head,rows):
    with (root/'results'/n).open('w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(head.split());w.writerows(rows)
def counts(frac,cap):
    out=[]
    for n in range(cap+1):
        w=(n+1)*frac-Fraction(1,2)
        if 0<=w<=n and w.denominator==1:out.append(n)
    return out
def paths(t,cands,rate):
    # Numbers of feasible prefixes ending at each candidate.
    acc=[]
    for i,ns in enumerate(cands):
        if i==0: acc.append({n:1 for n in ns});continue
        d=rate*abs(t[i]-t[i-1])
        acc.append({n:sum(v for last,v in acc[i-1].items() if abs(n-last)<=d) for n in ns})
    return acc
def summary(t,sets,rate):
    f=paths(t,sets,rate);b=paths(t[::-1],sets[::-1],rate)[::-1];total=sum(f[-1].values())
    supports=[]
    for ff,bb in zip(f,b):
        ways={k:ff[k]*bb[k] for k in ff}
        assert sum(ways.values())==total
        supports.append([k for k,v in ways.items() if v])
    return total,supports
def onestep(t,measure,true_total,rate):
    # Immediate exact reporting required. Only the present and past are seen.
    choices=[]; decoded=[]
    for i,ns in enumerate(measure):
        if i==0: possible=ns
        else:possible=[n for n in ns if abs(n-decoded[-1])<=rate*(t[i]-t[i-1])]
        if len(possible)==1:decoded.append(possible[0])
        elif len(possible)>1:
            choices.append(i)
            revealed=true_total[i]
            assert revealed in possible
            decoded.append(revealed)
        else:raise ValueError('Model failure')
    assert decoded==true_total
    return choices
def run():
    inputs=read('phases.tsv')
    certs=read('schedule.csv')
    results=[];advice=[]; totals=1
    for run in ['5','35']:
        data=[r for r in inputs if r['run']==run]
        t=[int(r['time_ns']) for r in data];assert all(a<b for a,b in zip(t,t[1:]))
        fq=[math.sin(float(r['dne_x'])/(1-float(r['dne_z'])))**2 for r in data]
        # For cap at most 24, all true fractions have reduced denominator <= 50.
        q=[Fraction(v).limit_denominator(50) for v in fq]
        assert max(abs(float(r)-v) for r,v in zip(q,fq))<1e-9
        truth=[int(r['water'])+int(r['protein']) for r in data]
        for k,f in enumerate(q):assert (truth[k]+1)*f-Fraction(1,2)==int(data[k]['water'])
        for cap in [6,8,12,16,24]:
            measure=[counts(f,cap) for f in q]
            for rate in [2,3,4,6]:
                m,states=summary(t,measure,rate)
                single=sum(len(x)==1 for x in states)
                actual=all(n in s for n,s in zip(truth,states))
                online=onestep(t,measure,truth,rate) if actual else None
                results.append([run,cap,rate,m,(m-1).bit_length() if m else '',sum(len(x)==1 for x in measure),single,int(actual),len(online) if actual else ''])
                if (cap,rate)!=(12,3):continue
                totals*=m
                part=[r for r in certs if r['run']==run]
                selected={t.index(int(r['selected_ns'])) for r in part}
                intervals=[(t.index(int(r['earliest_ns'])),t.index(int(r['selected_ns']))) for r in part]
                assert all(b<c for (a,b),(c,d) in zip(intervals,intervals[1:]))
                # Independent lower bound. Check at least two ways through each
                # interval with identical entry and exit, all extendable.
                for a,b in intervals:
                    left=states[a-1] if a else [None]
                    right=states[b+1] if b+1<len(t) else [None]
                    def local_count(l,r):
                        sub=[s[:] for s in states[a:b+1]]
                        if l!=None:sub[0]=[z for z in sub[0] if abs(z-l)<=rate*(t[a]-t[a-1])]
                        if r!=None:sub[-1]=[z for z in sub[-1] if abs(z-r)<=rate*(t[b+1]-t[b])]
                        return sum(paths(t[a:b+1],sub,rate)[-1].values())
                    assert max(local_count(l,r) for l in left for r in right)>=2
                clipped=[[truth[i]] if i in selected else a for i,a in enumerate(measure)]
                uniq,sol=summary(t,clipped,rate)
                assert uniq==1 and [a[0] for a in sol]==truth
                print(run,'joint bits',(m-1).bit_length(),'static',sum(len(a)==1 for a in measure),'history',single,'offline',len(selected),'online',len(online))
                for i,z in enumerate(data):
                    advice.append([run,z['time_ns'],q[i],'|'.join(map(str,measure[i])),'|'.join(map(str,states[i])),int(i in selected),int(i in online),sol[i][0],z['water'],z['protein']])
    print('Fixed length combined index bits at (cap,rate)=(12,3)',(totals-1).bit_length())
    write('paths.csv','run cap max_change_per_ns path_count whole_path_bits static_unique retrospect_unique true_history_included immediate_queries',results)
    write('timeline.csv','run time_ns fraction possible_N historical_N selected_offline queried_immediately recovered_N archived_W archived_P',advice)
if __name__=='__main__':run()

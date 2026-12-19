"""Exploratory cross-run observer on the selected checkpoints."""
import math
from check import read, write, q, decode, pairs

def change(a,b,mode):
    if mode=='total': return abs(sum(a)-sum(b))
    if mode=='components': return abs(a[0]-b[0])+abs(a[1]-b[1])
    raise ValueError(mode)

def train(data,mode):
    return max(math.ceil(change(x,y,mode)/(u-t))
               for (t,_,x),(u,_,y) in zip(data,data[1:]))

def infer(times,sets,mode,rate):
    # Edge condition imposed between successive stored checkpoints.
    def advance(ts,states):
        feasible = [states[0]]
        for i in range(1,len(ts)):
            radius=rate*abs(ts[i]-ts[i-1])
            feasible.append({a for a in states[i]
                             if any(change(a,b,mode)<=radius for b in feasible[-1])})
        return feasible
    left=advance(times,sets)
    right=advance(times[::-1],sets[::-1])[::-1]
    return [a & b for a,b in zip(left,right)]

def run():
    obs=read('phases.tsv','3bf334c73b3c6cebf36b8aa91d0853907c2698589c13529b2d1a7cabb370d64d')
    tracks={5:[],35:[]}
    for r in obs:
        i=int(r['run'])
        f=decode(float(r['dne_x']),float(r['dne_z']))
        tracks[i].append((int(r['time_ns']),f,(int(r['water']),int(r['protein']))))
    rows=[]
    for run,data in tracks.items():
        other=40-run
        t,f,truth=zip(*data)
        assert all(x<y for x,y in zip(t,t[1:]))
        sets=[{a for a in pairs(12) if abs(float(q(*a))-v)<=1e-9} for v in f]
        n=len(sets)
        for mode in ('total','components'):
            fitted=train(tracks[other],mode)
            for adjustment in (-1,0,1):
                rate=fitted+adjustment
                support=infer(t,sets,mode,rate)
                valid=all(support)
                assert valid or not any(support)
                breaches=sum(change(x,y,mode)>rate*(u-v)
                             for x,y,u,v in zip(truth,truth[1:],t[1:],t))
                preserved=sum(x in a for x,a in zip(truth,support))
                assert (preserved==n) or breaches>0
                assert all(a<=b for a,b in zip(support,sets))
                rows.append([run,other,n,mode,fitted,adjustment,rate,breaches,int(valid),
                             sum(len(s)==1 for s in sets),sum(len(s)==1 for s in support),
                             sum({x}==a for x,a in zip(truth,support)),preserved])
    write('history.csv','test_run other_run n mode other_max_rate adjustment used_rate violated_edges feasible static_singletons history_singletons history_correct actual_pair_in_set',rows)
if __name__=='__main__':run()

"""Select a minimum fixed set of extra count checks without looking at the masked truth."""
from itertools import combinations
from history import read,write,decode,pairs,q,train,infer

def plan(t,support,rate):
    # Track pairs of histories that differ every step since their latest divergence.
    active={}
    chosen=[]
    def link(i,a,b):
        return abs(sum(a)-sum(b))<=rate*(t[i]-t[i-1])
    for i,row in enumerate(support):
        cur={}
        for a,b in combinations(sorted(row),2):
            # Paths can start together through a shared predecessor.
            if i==0 or any(link(i,u,a) and link(i,u,b) for u in support[i-1]):
                cur[a,b]=i
            # Or continue a previously diverging pair in either orientation.
            for (u,v),start in active.items():
                if link(i,u,a) and link(i,v,b) or link(i,v,a) and link(i,u,b):
                    cur[a,b]=max(cur.get((a,b),-1),start)
        # If paths can rejoin, an extra observation must hit this interval.
        must=[start for (a,b),start in cur.items()
              if i==len(t)-1 or any(link(i+1,a,v) and link(i+1,b,v) for v in support[i+1])]
        if must:
            chosen.append((max(must),i))
            cur={}
        active=cur
    return chosen

def check_all(t,support,rate,selected):
    # Verify by comparing arbitrary ordered path pairs, including paths with multiple divergences.
    active={(None,None,False)}
    for i,row in enumerate(support):
        nxt=set()
        for a in row:
            for b in row:
                if i in selected and sum(a)!=sum(b):continue
                for u,v,prior in active:
                    if not i or max(abs(sum(a)-sum(u)),abs(sum(b)-sum(v)))<=rate*(t[i]-t[i-1]):
                        nxt.add((a,b,prior or a!=b))
        active=nxt
    return bool(active) and not any(hit for _,_,hit in active)

def run():
    obs=read('phases.tsv','3bf334c73b3c6cebf36b8aa91d0853907c2698589c13529b2d1a7cabb370d64d')
    tracks={5:[],35:[]}
    for r in obs:
        i=int(r['run'])
        f=decode(float(r['dne_x']),float(r['dne_z']))
        tracks[i].append((int(r['time_ns']),f,(int(r['water']),int(r['protein']))))
    rows=[]
    for run,data in tracks.items():
        t,f,x=zip(*data)
        sets=[{a for a in pairs(12) if abs(float(q(*a))-v)<=1e-9} for v in f]
        rate=train(tracks[40-run],'total')
        support=infer(t,sets,'total',rate)
        assert all(support)
        assert all(len({sum(a) for a in row})==len(row) for row in support)
        intervals=plan(t,support,rate)
        assert all(a<=b for a,b in intervals)
        assert all(b<c for (_,b),(c,_) in zip(intervals,intervals[1:]))
        selected={b for a,b in intervals}
        assert check_all(t,support,rate,selected)
        # For each witness, observing even every outside total fails to distinguish a pair.
        for a,b in intervals:
            assert not check_all(t,support,rate,set(range(len(t)))-set(range(a,b+1)))
        # Reveal the actual total only after selecting all checkpoints.
        partial=[{a for a in s if sum(a)==sum(x[i])} if i in selected else s for i,s in enumerate(support)]
        full=infer(t,partial,'total',rate)
        assert all(s=={v} for s,v in zip(full,x))
        for a,b in intervals:rows.append([run,rate,t[a],t[b],b-a+1,sum(x[b])])
        print('Run',run,'selected',len(intervals),'of',len(t),'including',sum(a==b for a,b in intervals),'forced singletons')
    write('schedule.csv','run bound earliest_ns selected_ns divergence_length_samples revealed_total',rows)
if __name__=='__main__':run()

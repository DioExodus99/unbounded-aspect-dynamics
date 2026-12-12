"""Count full eight-cell action tables, with local order and flag labels fixed."""
from model import *
from collections import Counter
def main():
    groups=list(csv.DictReader((OUT/'groups.tsv').open(),delimiter='\t'))
    assert len(groups)==600
    cols=list(groups[0].keys())[8:]
    rows=[]
    for rule in ['joint sphere','guarded']:
        for j,(s,r) in enumerate(MON):
            subset=[v for v in groups if v['rule']==rule and float(v['sensitivity'])==s and float(v['false_rate'])==r]
            assert len(subset)==50
            rows.append([j,s,r,rule,5000000,*[sum(int(v[k]) for v in subset) for k in cols]])
        print(rule,dict(zip(cols,np.array([u[5:] for u in rows[-6:]]).sum(0).tolist())))
    write('monitors',['monitor','sensitivity','false_rate','rule','designs',*cols],rows)
    counts=[Counter(),Counter()]
    # h > 1/2. The sign of a decision depends on the local laws and alert settings,
    # independent of the target and separate reliabilities. Check BOTH extremes.
    # Enumerate the other parameters, giving each result multiplicity 10*10.
    for f in range(50):
        loc=np.arange(1000)*10
        idx=(np.arange(6)[:,None]*100000+loc).ravel()
        q,v,e,c=solve(f,np.r_[idx,idx+90009])
        for k in range(2):
            a=v[:,:,5+k].astype('int64')
            assert np.array_equal(a[:6000],a[6000:])
            buckets=np.bincount((a[:6000]+1)@(3**K))
            counts[k].update({int(b):int(buckets[b])*100 for b in np.flatnonzero(buckets)})
    records=[]
    for name,h in zip(['joint sphere','guarded'],counts):
        assert sum(h.values())==SIZE
        print(name,len(h),'tables',h.most_common(2))
        for b,n in h.most_common():
            vec=''.join('IDK'[int(x)] for x in (b//(3**K))%3)
            records.append([name,vec[:4],vec[4:],n])
    write('tables','rule flag_off flag_on designs',records)
if __name__=='__main__':main()

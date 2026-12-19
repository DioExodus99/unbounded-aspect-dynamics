"""UAD 21 through 40. Run with ordinary Python 3.10+ assertions."""
import csv, json, math
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from pathlib import Path
from hashlib import sha256

base=Path(__file__).resolve().parent
def load(name,digest):
    f=base.parent/'inputs'/name
    assert sha256(f.read_bytes()).hexdigest()==digest
    with f.open(encoding='utf-8') as r:return list(csv.DictReader(r,delimiter='\t' if name.endswith('tsv') else ','))
raw=load('phases.tsv','3bf334c73b3c6cebf36b8aa91d0853907c2698589c13529b2d1a7cabb370d64d')
schedules=load('schedule.csv','bd03da2a5ddde458771c91c4b77f5ebe854925ac9b97baa62638c50a2063761a')
episodes=load('interruptions.tsv','562e31cab52f1224aeb61720d88d87dc2f9fac71d4461f97bb19626d5096892f')
records=[]
def add(n,question,answer,checks,limit):
    assert n==21+len(records) and len(checks)==4 and len(set(checks))==4 and question.endswith('?')
    records.append(dict(n=n,question=question,answer=answer,checks=checks,limit=limit))
def fraction(x):return F(2*x[0]+1,2*(sum(x)+1))
def grid(cap):return [(w,n-w) for n in range(cap+1) for w in range(n+1)]
def odd(n):
    while n%2==0:n//=2
    return n
def unique(options):return sum(len(v)==1 for v in options)
def dotpair(x):return int(x['water']),int(x['protein'])
truth=[dotpair(x) for x in raw]
q=[];errors=[]
for r,pair in zip(raw,truth):
    x,y,z=(float(r['dne_'+k]) for k in 'xyz')
    a=x/(1-z)
    est=math.sin(a)**2
    errors.append((abs(x*x+y*y+z*z-1),abs(a-float(r['alpha_rad'])),abs(est-float(r['q'])),abs(est-float(fraction(pair)))))
    q.append(F(est).limit_denominator(50))
assert len(q)==1000 and q==list(map(fraction,truth))
assert max(map(max,errors))<1e-9
add(21,'Can the recorded sphere coordinates recover the local oxygen fraction?',
    'Yes. In both rotary pump simulations the recovered fraction agrees with the archived counts at all 1,000 checkpoints.',
    [f'The largest error in squared sphere radius was {max(x[0] for x in errors):.2g}.',
    f"The recovered angle differed from the stored angle by at most {max(x[1] for x in errors):.2g} radians.",
    "Taking the squared sine matched every stored fraction to within one billionth.",
    "Direct calculation from the two oxygen counts independently gave the same 1,000 fractions."],
    'This verifies a conversion within the archive. The saved fraction was itself calculated from these counts.')
states=grid(12)
def allowed(cap):
    lookup={}
    for x in grid(cap):lookup.setdefault(fraction(x),set()).add(x)
    return [lookup.get(v,set()) for v in q]
origin=allowed(12)
half=Counter(t for t,f in zip(truth,q) if f==F(1,2))
assert half=={(1,1):12,(2,2):27,(3,3):1}
assert [x for x in states if fraction(x)==F(1,2)]==[(i,i) for i in range(7)]
scaled=[(3*w+1,3*p+1) for w,p in states]
assert all(fraction(x)==fraction(y) and x!=y for x,y in zip(states,scaled))
add(22,'Can one contact angle describe different physical neighborhoods?',
    'Yes. A 45° contact angle covered three different pairs of water and protein oxygen counts in these runs.',
    [f'Run 5 had {q[:349].count(F(1,2))} equal-mixture readings and run 35 had {q[349:].count(F(1,2))}.',
     'The observed pairs (1,1), (2,2) and (3,3) appeared 12, 27 and 1 times.',
     'Allowing totals from zero through 12 gives seven equal-mixture pairs.',
     'Replacing each count x by 3x + 1 preserved the fraction for all 91 starting pairs when the ceiling was removed.'],
    'The ambiguity concerns the mixture fraction. A second, independently calibrated scale reading could resolve it.')
exact=unique(origin)
def target(options,f):return unique([{f(v) for v in vs} for vs in options])
flags=[target(origin,f) for f in (lambda x:x[1]>0,lambda x:x[0]>0,lambda x:x[1]>x[0],lambda x:x[0]==x[1])]
assert exact==709 and flags[0]==786 and flags[2:]==[1000]*2
assert all((v>F(1,2))==(a>b) for v,(a,b) in zip(q,truth))
add(23,'Does uncertainty about the number of contacts prevent a useful answer?',
    'The observer can always tell which count is larger or whether they tie. Even the presence of a protein contact can remain uncertain.',
    [f'Both counts are unique at {exact} checkpoints with a ceiling of 12.',
     f'Protein presence or absence is settled at {flags[0]} checkpoints.',
     f'Water presence or absence is settled at {flags[1]} checkpoints.',
     'Comparing each fraction with one half gave the correct count ordering including ties at every checkpoint.'],
    'The exact comparisons rely on equal smoothing of the two counts. Near a tie, rounding can change the conclusion.')
runs=[5,35]
indices={r:[i for i,x in enumerate(raw) if int(x['run'])==r] for r in runs}
assert indices[5]==list(range(349)) and indices[35]==list(range(349,1000))
caps={r:max(sum(truth[i]) for i in indices[r]) for r in runs}
assert caps=={5:6,35:6}
miss=allowed(5)
# Counterexample at q=1/2: a new (4,4) is silently excluded by a ceiling of six.
assert fraction((4,4))==fraction((1,1))
false=[v for v in grid(12) if sum(v)>6 and len([x for x in grid(6) if fraction(x)==fraction(v)])==1]
assert false
example=false[0]; guess=next(x for x in grid(6) if fraction(x)==fraction(example))
add(24,'Would the largest total from a different run give a safe ceiling?',
    'A ceiling of six covers both selected runs. It can silently force a wrong answer on a new neighborhood.',
    [f'Both runs separately peaked at six. Applying that cap gave {unique(allowed(6))} unique pairs.',
     f'Dropping the ceiling to five excludes the recorded pair in {sum(v not in s for v,s in zip(truth,miss))} rows.',
     f'Allowing totals through 24 instead leaves {unique(allowed(24))} unique pairs from exact fractions alone.',
     f'Among pairs with totals seven through 12, {len(false)} give one false fit under the cap of six. For example {example} is read as {guess}.'],
    'The ceiling comes from the archive. A prediction about unseen runs needs an independent physical justification.')
def rounded(d):
    alias={}
    for x in states:alias.setdefault(round(fraction(x),d),set()).add(x)
    return [alias[round(v,d)] for v in q]
ra=[unique(rounded(i)) for i in range(1,4)]
gaps=sorted(set(map(fraction,states)))
def collisions(d):return len(gaps)-len({round(x,d) for x in gaps})
assert all(collisions(i)==0 for i in (3,4)) and ra[2]==exact
add(25,'How many decimal places preserve all distinct contact fractions under the chosen ceiling?',
    'Three decimal places suffice for every allowed fraction, even though exact fractions can already hide the total.',
    [f'The 91 allowed pairs produce {len(gaps)} distinct fractions.',
     f'Rounding to tenths leaves {ra[0]} uniquely decoded archived pairs.',
     f'Rounding to hundredths loses {collisions(2)} distinct fraction values across the full menu and resolves {ra[1]} archived pairs.',
     f'Thousandths preserve all {len(gaps)} fractions and all {ra[2]} previously unique archive answers.'],
    'This assumes nearest rounding with ties to even. Measurement noise is a separate uncertainty.')
def encoded(fn):return [[x for x in s if fn(sum(x))==fn(sum(v))] for s,v in zip(origin,truth)]
parity=encoded(lambda n:n%2)
assert all(set(p)==s for p,s in zip(parity,origin))
ambig=[(a,b) for a,b in combinations(states,2) if fraction(a)==fraction(b)]
assert all((sum(a)-sum(b))%2==0 for a,b in ambig)
assert all(len({sum(x)%m for x in states if fraction(x)==F(1,2)})<7 for m in range(2,7))
mods=[m for m in range(2,14) if all(sum(a)%m!=sum(b)%m for a,b in ambig)]
add(26,'Would an extra bit telling us whether the total is odd or even help?',
    'No. An exact fraction already gives the parity of the total. A different choice of side information matters.',
    [f'All {len(ambig)} pairs of distinct neighborhoods sharing a fraction had matching parity.',
     'Adding the parity bit left all 1,000 candidate sets unchanged.',
     'No remainder after division by two through six can separate the seven pairs at one half.',
     f'The smallest divisor whose remainder resolves every pair on the grid is {min(mods)}.'],
    'This concerns exact fractions with the stated smoothing. An uncertain fraction can make parity useful.')
def space(fn):
    return min(abs(fraction(a)-fraction(b)) for a,b in combinations(states,2) if fn(sum(a))==fn(sum(b)))
codes=[lambda n:n//2,lambda n:odd(n+1),lambda n:n]
distances=[space(fn) for fn in codes]
assert distances==[F(1,264),F(1,24),F(1,13)] and all(len({fn(n) for n in range(13)})==7 for fn in codes[:2])
assert fraction((5,6))==F(11,24)
add(27,'Can seven labels recover the missing scale even if the recorded fraction is imperfect?',
    'Yes. Add one to the total and divide out every factor of two. The resulting odd label permits any absolute fraction error strictly below 1/48.',
    ['Grouping neighboring totals in pairs gives seven labels but a minimum fraction separation of only 1/264 within a label.',
     'The odd labels give a minimum separation of 1/24 over all 91 allowed count pairs.',
     'Seven equal mixtures need seven distinct labels. The pair (5,6) has fraction 11/24 and must share a label with one of them. This prevents a larger minimum separation.',
     'Saving the full total increases the minimum separation to 1/13.'],
    'An exact extra label takes independent information. The 1/48 guarantee ends at the midpoint, where two readings may agree.')
def interval_n(e):return unique([[x for x in s if abs(sum(x)-sum(y))<=e] for s,y in zip(origin,truth)])
diff=min(abs(sum(a)-sum(b)) for a,b in ambig)
assert diff==2 and interval_n(1)==1000
mid=[x for x in states if fraction(x)==F(1,2) and abs(sum(x)-3)<=1]
assert mid==[(1,1),(2,2)]
add(28,'Does a total-count sensor accurate to within one contact always suffice?',
    'No. Centering an error band on the true total makes recovery look perfect, but an actual one-count displacement can create a tie.',
    ['Distinct totals sharing a fraction differ by at least two in the full menu.',
     'A band of one centered on the archived total leaves every archived pair unique.',
     'A reported total of three with one count of possible error and fraction one half fits (1,1) and (2,2).',
     f'Widening the centered band to two gives {interval_n(2)} unique archive pairs.'],
    'The distinction is between allowing uncertainty around an exact input and guaranteeing recovery for every possible displaced input.')
t=[int(r['time_ns']) for r in raw]
N=list(map(sum,truth))
I=range(len(t))
allsets=[{sum(x) for x in s} for s in origin]
assert all(len(u)==len(v) for u,v in zip(allsets,origin))
edges={r:list(zip(idx,idx[1:])) for r,idx in indices.items()}
rate={r:max(math.ceil(abs(N[j]-N[i])/(t[j]-t[i])) for i,j in e) for r,e in edges.items()}
assert rate=={5:3,35:3}
radius={j:rate[40-r]*(t[j]-t[i]) for r,ee in edges.items() for i,j in ee}
def scan(seq,back=False,gap=radius):
    ans=[set() for _ in I]
    for idx in indices.values():
        order=idx[::-1] if back else idx
        ans[order[0]]=seq[order[0]]
        for i,j in zip(order,order[1:]):
            ans[j]={x for x in seq[j] if any(abs(x-y)<=gap[max(i,j)] for y in ans[i])}
    return ans
def support(seq,gap=radius):
    return [a&b for a,b in zip(scan(seq,gap=gap),scan(seq,True,gap))]
past=scan(allsets)
future=scan(allsets,True)
whole=support(allsets)
assert all(N[i] in whole[i] for i in I)
k=next(i for i in indices[5] if t[i]==97)
assert q[k]==F(1,4) and allsets[k]=={1,5,9}
assert allsets[k-1]=={4} and past[k]=={1,5}
assert allsets[k+1]=={5} and future[k]=={5}
assert whole[k]=={5} and truth[k]==(1,4)
add(29,'How does a later reading reveal what surrounded sodium at 97 nanoseconds in run 5?',
    'The archived answer is one water oxygen and four protein oxygens. The fraction alone left three possibilities.',
    ['At 97 ns the fraction is one quarter. The compatible totals are 1, 5 and 9.',
     'At 96 ns only total 4 fits. A limit of three contacts per nanosecond removes 9.',
     'At 98 ns only total 5 fits. Reaching 5 from 1 would require a jump of four.',
     'The remaining total 5 implies one water oxygen and four protein oxygens, matching the hidden row.'],
    'This is reconstruction after the fact. The 98 ns reading would be unavailable at 97 ns.')
assert unique(whole)==809
both=sum(len(past[i])>1 and len(future[i])>1 and len(whole[i])==1 for i in I)
add(30,'How much does a reader gain from having both earlier and later observations?',
    f'The entire angle record identifies {unique(whole)} pairs. Reading forward alone identifies {unique(past)}.',
    [f'The largest rounded-up rate of total change in each run was three contacts per ns. Each run used the other run’s limit.',
     f'Reading backward alone identifies {unique(future)} pairs.',
     f'At {both} checkpoints, combining the two directions gives a unique pair even though neither direction suffices on its own.',
     'All 1,000 archived pairs remain possible under the combined rule.'],
    'The rule bounds the difference between sampled totals. It says nothing about how many exchanges occurred in between.')
def queried(look):
    queries=set()
    for idx in indices.values():
        prev=None
        for i in idx:
            next_i=min(i+look,idx[-1])
            ok=allsets[next_i]
            for j in range(next_i,i,-1):
                ok={a for a in allsets[j-1] if any(abs(a-b)<=radius[j] for b in ok)}
            if prev is not None:ok={a for a in ok if abs(a-prev)<=radius[i]}
            if len(ok)>1:
                queries.add(i)
                found=N[i]
            else:found,=ok
            assert found in ok and found==N[i]
            prev=found
    return queries
def fullquery():
    return {i for i in I if len([v for v in future[i] if i not in radius or abs(v-N[i-1])<=radius[i]])>1}
qs=[queried(i) for i in [0,1,2,3,4,8]]+[fullquery()]
assert len(qs[0])==146 and all(a>=b for a,b in zip(qs,qs[1:]))
add(31,'Can waiting briefly reduce requests for an extra measurement?',
    f'An observer who must answer in order requests {len(qs[0])} totals immediately. Waiting for one more retained angle reduces the cost to {len(qs[1])}.',
    [f'Without waiting, run 5 requires {len(qs[0]&set(indices[5]))} readings and run 35 requires {len(qs[0]&set(indices[35]))}.',
     f'Looking ahead two retained rows requires {len(qs[2])} extra readings.',
     f'Using the entire remaining angle record, the same rule requests {len(qs[-1])} totals.',
     'Across all seven waiting rules, every reconstructed pair matched the archive. More waiting never introduced a new query time.'],
    'Waiting is in retained records, which are unevenly spaced. This rule requests only the current total and must settle one row before the next.')
def ways(options):
    counts=[]
    for ids in indices.values():
        prev={v:1 for v in options[ids[0]]}
        for i in ids[1:]:
            prev={v:sum(c for w,c in prev.items() if abs(w-v)<=radius[i]) for v in options[i]}
        counts.append(sum(prev.values()))
    return counts
card=ways(allsets)
bits=[(x-1).bit_length() for x in card]
total=math.prod(card)
assert bits==[39,130] and (total-1).bit_length()==169
independent=math.prod(map(len,allsets))
assert independent>total and total==math.prod(ways(whole))
add(32,'How much ambiguity remains across the whole history?',
    'Even with all fractions known, distinguishing every remaining pair of histories would take 169 bits in an ideal fixed-length index.',
    [f'Treating the checkpoints as unrelated allows enough histories to require {(independent-1).bit_length()} bits.',
     f'Counting only adjacent changes allowed by the model leaves {card[0]:,} complete histories for run 5.',
     f'Run 35 alone requires {bits[1]} bits. Run 5 alone requires {bits[0]}.',
     'Eliminating the states already ruled out by the two directional scans preserved the exact path count.'],
    'An index assumes an encoder that already knows the history and a decoder that has the angles and timing rule. It is not a sensor count.')
lookup={(int(r['run']),int(r['time_ns'])):i for i,r in enumerate(raw)}
def stamp(r,col='selected_ns'):return lookup[int(r['run']),int(r[col])]
A={stamp(r) for r in schedules}
assert len(A)==len(schedules)==131 and all(N[stamp(r)]==int(r['revealed_total']) for r in schedules)
def reveal(idx):return [{N[i]} if i in idx else allsets[i] for i in I]
def ambiguous(selected):
    # Pairs of histories agree at all selected rows. Can they disagree anywhere?
    for idx in indices.values():
        prev={(a,b):a!=b for a in allsets[idx[0]] for b in allsets[idx[0]] if idx[0] not in selected or a==b}
        for i in idx[1:]:
            cur={}
            for a in allsets[i]:
                for b in allsets[i]:
                    if i in selected and a!=b:continue
                    matches=[flag for (u,v),flag in prev.items() if abs(u-a)<=radius[i] and abs(v-b)<=radius[i]]
                    if matches:cur[a,b]=a!=b or any(matches)
            prev=cur
        if any(prev.values()):return True
    return False
witness=[(stamp(r,'earliest_ns'),stamp(r)) for r in schedules]
assert all(b<c for (a,b),(c,d) in zip(witness,witness[1:]))
assert not ambiguous(A)
assert all(ambiguous(set(I)-set(range(a,b+1))) for a,b in witness)
assert ways(reveal(A))==[1,1]
add(33,'Why do 131 fixed total readings suffice for these two angle sequences?',
    'The 131 selected totals separate every allowed history. Fewer fixed readings cannot do this under the same assumptions.',
    [f'The schedule uses {len(A&set(indices[5]))} totals in run 5 and {len(A&set(indices[35]))} in run 35.',
     'A paired-history search found no two different legal paths that agree at every selected time.',
     'For each of 131 disjoint intervals, revealing every total outside that interval still left a pair of possible paths. A fixed schedule must cover each interval.',
     'Revealing the archived totals at exactly the chosen times left one full path per run.'],
    'Times were selected using the full angle record. The 131 total readings exclude the cost of training the change limit on the other run.')
def unique_if_leave(out):
    opts=reveal(A-{out})
    true=support(opts)
    return sum(len(v)>1 for v in true)
depth=[unique_if_leave(i) for i in sorted(A)]
surviving=[(int(raw[i]['run']),t[i]) for i,d in zip(sorted(A),depth) if d==0]
assert surviving==[(35,281)]
add(34,'Would losing one selected count always spoil the archived reconstruction?',
    f'Of 131 individual losses, {sum(d>0 for d in depth)} leave at least one unknown pair on these particular records.',
    ['Only the loss at 281 ns in run 35 leaves the archived path unique given the other readings.',
     f'{depth.count(1)} losses make exactly one checkpoint ambiguous.',
     f'{sum(d>=2 for d in depth)} losses affect at least two checkpoints.',
     f'The largest effect was {max(depth)} unresolved checkpoints after one erased total.'],
    'Failure to distinguish every possible history is a stronger requirement than losing uniqueness on one realized record.')
def pair_at(i,n):
    w=q[i]*(n+1)-F(1,2)
    assert w.denominator==1
    return int(w),n-int(w)
def flag(i,n):return pair_at(i,n)[1]>0
def first_conflict(target):
    # Track paths equal through the prior selection. A pair that diverges
    # from a common state and has a common successor gives a witness interval.
    intervals=[]
    for idx in indices.values():
        prev={}
        for i in idx:
            active={}
            for a,b in combinations(sorted(whole[i]),2):
                hit=target(i,a)!=target(i,b)
                if i==idx[0] or any(max(abs(a-p),abs(b-p))<=radius[i] for p in whole[i-1]):
                    active[a,b,hit]=i
                for (u,v,prior),start in prev.items():
                    # For sorted pairs with a common distance bound, any crossed
                    # match also permits the sorted match.
                    if max(abs(u-a),abs(v-b))<=radius[i]:
                        key=a,b,hit or prior
                        active[key]=max(active.get(key,-1),start)
            closed=[start for (a,b,d),start in active.items() if d and
                (i==idx[-1] or any(max(abs(a-p),abs(b-p))<=radius[i+1] for p in whole[i+1]))]
            if closed:
                intervals.append((max(closed),i))
                active={}
            prev=active
    return intervals
assert first_conflict(lambda i,n:n)==witness
events=first_conflict(flag)
B={b for a,b in events}
assert all(b<c for (a,b),(c,d) in zip(events,events[1:]))
def disagreement(selected):
    # Independent ordered-pair search on raw states, with arbitrary reunions.
    for idx in indices.values():
        prev={(0,0):False}
        for i in idx:
            cur={}
            for x in allsets[i]:
                for y in allsets[i]:
                    if i in selected and x!=y:continue
                    hits=[d for (u,v),d in prev.items() if i==idx[0] or max(abs(u-x),abs(v-y))<=radius[i]]
                    if hits:cur[x,y]=any(hits) or flag(i,x)!=flag(i,y)
            prev=cur
        if any(prev.values()):return True
    return False
assert not disagreement(B)
assert all(disagreement(set(I)-set(range(a,b+1))) for a,b in events)
given=support(reveal(B))
assert all({flag(i,n) for n in row}=={truth[i][1]>0} for i,row in enumerate(given))
unknown=sum(len({flag(i,n) for n in row})>1 for i,row in enumerate(whole))
add(35,'How many extra totals are needed if we ask only whether protein contact is present?',
    f'The minimum falls from 131 to {len(B)} fixed total readings for the complete yes or no record.',
    [f'Before additional checks, {unknown} timestamps still allow both presence and absence after using the angle history.',
     f'The first possible disagreement endings select {len(B&set(indices[5]))} times in run 5 and {len(B&set(indices[35]))} in run 35.',
     f'Paired paths agree on all protein flags after these checks. Each of {len(events)} disjoint intervals still permits a flag disagreement when every outside total is known.',
     f'All 1,000 stored flags are recovered even though {1000-unique(given)} pairs remain ambiguous.'],
    'The target is proximity to any protein oxygen at each retained timestamp. Recovery does not establish the identity of that oxygen.')
def uniform(j):
    out=set()
    for r,cost in [(5,32),(35,99)]:
        ids=indices[r]
        out.update(ids[(len(ids)*(m*8+j))//(cost*8)] for m in range(cost))
    return out
equal=[uniform(i) for i in range(8)]
assert all(len(a)==131 for a in equal)
equal_resolved=[unique(support(reveal(a))) for a in equal]
bestlocal=set(sorted(I,key=lambda i:(-len(allsets[i]),i))[:131])
besthist=set(sorted(I,key=lambda i:(-len(whole[i]),i))[:131])
assert all(ambiguous(a) for a in equal+[bestlocal,besthist])
add(36,'Would 131 evenly spaced or locally uncertain checks perform as well?',
    'No tested comparison matched the schedule that looks for disagreements across complete paths.',
    [f'Eight offsets spaced by retained row index recovered between {min(equal_resolved)} and {max(equal_resolved)} pairs from the same 32 and 99 readings per run.',
     f'Checking the 131 largest local candidate lists resolved {unique(support(reveal(bestlocal)))} pairs.',
     f'Checking the 131 largest lists after both time scans resolved {unique(support(reveal(besthist)))} pairs.',
     'Each comparison permits at least one pair of different complete histories with identical extra readings. The original schedule permits none.'],
    'The local rules break ties in file order and pool both runs. The eight offsets do not represent every possible evenly spaced design.')
corrupt=Counter()
for i in sorted(A):
    without=support(reveal(A-{i}))
    for delta in [-2,-1,1,2]:
        a=N[i]+delta
        assert 0<=a<=12
        if a not in allsets[i]:outcome='fraction'
        elif a not in without[i]:outcome='time'
        else:outcome='wrong'
        corrupt[abs(delta),outcome]+=1
    for a in allsets[i]-{N[i]}:
        corrupt[0,'wrong' if a in without[i] else 'time']+=1
assert sum(corrupt[0,y] for y in ('wrong','time'))==419
assert corrupt[1,'fraction']==262 and sum(corrupt[2,x] for x in ('fraction','time','wrong'))==262
add(37,'Can a mistaken auxiliary reading pass every consistency check?',
    f"Yes. Of 419 single replacements matching their stored fraction, {corrupt[0,'wrong']} fit the remaining record while changing its answer.",
    ['All 262 one-count errors across 131 selected positions violate the local fraction immediately.',
     f"Of 262 two-count errors, {corrupt[2,'fraction']} conflict with the local fraction.",
     f"Neighbor and other total constraints reject a further {corrupt[2,'time']} two-count errors.",
     f"The remaining {corrupt[2,'wrong']} two-count errors leave at least one feasible history that excludes the true pair at that position."],
    'These are exhaustive substitutions under one error at a time. They do not estimate any instrument’s error rate.')
missing=[(i,j) for i,j in (p for e in edges.values() for p in e) if t[j]-t[i]>1]
assert sum(len(e) for e in edges.values())==998
skip=sum(t[j]-t[i]-1 for i,j in missing)
compressed=support(allsets,{j:3 for j in radius})
jumps=sum(abs(N[i]-N[j])>3 for i,j in missing)
after_gap={b for _,b in missing}
gapped=support(allsets,{j:(12 if j in after_gap else 3) for j in radius})
assert all(N[i] in gapped[i] for i in I)
wrong=sum(len(x)==1 and N[i] not in x for i,x in enumerate(compressed))
lost=sum(N[i] not in x for i,x in enumerate(compressed))
assert wrong==lost==jumps==0 and all(a<=b<=c for a,b,c in zip(compressed,whole,gapped))
add(38,'Does counting rows instead of nanoseconds change what seems recoverable?',
    f'Yes. Ignoring {skip} skipped internal timestamps raises apparent recovery from {unique(whole)} to {unique(compressed)} pairs by imposing a tighter rule.',
    [f'Among 998 within-run steps, {len(missing)} span more than one ns and the largest spans {max(t[j]-t[i] for i,j in missing)} ns.',
     'The compressed clock still permits all archived jumps, so checking the true path alone would miss the error.',
     f'The compressed clock drops {sum(len(y)-len(x) for x,y in zip(compressed,whole))} valid candidate totals across {sum(a!=b for a,b in zip(compressed,whole))} rows.',
     f'Ignoring all links across gaps keeps all true pairs and resolves {unique(gapped)}, versus {unique(whole)} with the elapsed-time rule.'],
    'This uses the actual retained timestamps. Gap interiors were not reconstructed.')
closed=[r for r in episodes if r['return_ns']]
open_=[r for r in episodes if not r['return_ns']]
assert len(closed)==14 and len(open_)==2
assert all(int(r['return_ns'])-int(r['loss_ns'])==int(r['zero_samples']) for r in closed)
# Capture an episode when at least one scheduled point intersects its logged flagged run.
def captured(r,step,offset):
    loss=int(r['loss_ns'])
    return (offset-loss)%step<int(r['zero_samples'])
def hits(step):return [sum(captured(r,step,offset) for r in closed) for offset in range(step)]
assert min(hits(3))==14
full=[int(r['zero_samples']) for r in closed]
assert min(full)==3 and max(full)==9
add(39,'How many completed contact interruptions could a slower observer miss?',
    f'At a five-nanosecond cadence the observer would sample at least one flagged time in {min(hits(5))} to {max(hits(5))} of 14 completed interruptions, depending on offset.',
    [f'The two runs have {sum(r["run"]=="5" for r in closed)} and {sum(r["run"]=="35" for r in closed)} completed interruptions. Two more remained open at the end.',
     'Every recorded return time matches its onset plus its three to nine zero-contact samples.',
     'Each of the three offsets at a three-nanosecond cadence intersects all 14 completed interruptions.',
     f'At a ten-nanosecond cadence the ten offsets intersect {min(hits(10))} to {max(hits(10))} completed interruptions.'],
    'A single hit need not reveal a run’s length or distinguish two nearby losses. These counts concern known intervals, not reconstructed onsets.')
# Count net entries possible when only endpoint memberships can be compared.
all_edges=[(i,j) for e in edges.values() for i,j in e]
def overlap(k):
    lower=sum(max(0,truth[j][k]-truth[i][k]) for i,j in all_edges)
    upper=sum(truth[j][k] for i,j in all_edges)
    return lower,upper
lo,hi=overlap(0)
lp,hp=overlap(1)
same=[(i,j) for i,j in all_edges if truth[i]==truth[j]]
assert lo<hi and lp<hp and all(N[i]>0 for i,j in same)
# Construct both witness histories by nested sets or time-specific labels.
for k in (0,1):
    nested=[set(range(x[k])) for x in truth]
    disjoint=[{(i,l) for l in range(x[k])} for i,x in enumerate(truth)]
    assert all(len(b)==len(c)==x[k] for b,c,x in zip(nested,disjoint,truth))
    assert tuple(sum(len(states[j]-states[i]) for i,j in all_edges) for states in (nested,disjoint))==overlap(k)
add(40,'If every count is known, can an outside observer tell whether the same oxygen atoms remained nearby?',
    'No. Histories that keep as many labels as possible and histories that replace every label give exactly the same contact counts.',
    [f'Both counts remain unchanged on {len(same)} of the 998 consecutive pairs of retained checkpoints.',
     f'Across all steps, water oxygen labels present at the later endpoint but absent at the earlier one can total {lo:,} to {hi:,}.',
     f'For protein oxygens the corresponding count spans {lp:,} to {hp:,}.',
     'Constructing nested sets and disjoint sets of labels for each species attains both endpoints while reproducing every count.'],
    'These are combinatorial limits under unrestricted identities. Geometry, a fixed atom inventory or individual trajectories may narrow them. Intermediate exits and returns remain uncounted.')
assert len(records)==20
(base/'questions.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Verified 20 questions over 1,000 rotary pump checkpoints and 16 logged intervals.')

"""Observer checks 61–80. Run Python 3.10+ with assertions enabled."""
from pathlib import Path
from statistics import mean, median
from math import ceil
import csv, hashlib, json, os, re

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("UAD_ROOT", HERE.parents[2]))
table = ROOT / "results/glimpse/comparisons.tsv"
assert hashlib.sha256(table.read_bytes()).hexdigest() == "2c3359cb080ac5e2e608c62e5b48283e50082609f58a10a2adbc4cf3732c0d86"
with table.open(encoding="utf-8", newline="") as f:
    data = {int(x["phase"]): x for x in csv.DictReader(f, delimiter="\t")}
records = []
def add(n, question, answer, checks, limit):
    assert question.endswith("?") and n == 61 + len(records) and len(set(checks)) == 4
    assert all(v.strip() and not set(";:").intersection(v) for v in [question,answer,*checks,limit])
    records.append(dict(n=n,question=question,answer=answer,checks=checks,limit=limit))

def pct(x):
    return f"{x:.1%}"
def pts(x):
    return f"{100*x:+.2f}"
def fmt(x):
    return f"{x:+.3f}".replace("-0.000","0.000")
def group(start,n=20):
    return [data[i] for i in range(start,start+n)]
def rate(row,key):
    return float(row[key])
def rates(rows,key="gap"):
    return [rate(r,key) for r in rows]
def size(row,key):
    return int(row["n_"+key])
def num(row,key):
    y = size(row,key)*rate(row,key)
    assert abs(y-round(y)) < 1e-8
    return round(y)
def support(row):
    m = re.fullmatch(r"(\d+) shared setting\(s\) contained (\d+) and (\d+) eligible trials. The sum of the smaller cell counts was (\d+). The full source-condition counts are given below.",row["detail"])
    s,l,r,w = map(int,m.groups())
    assert 0 < s <= w <= min(l,r) and l <= size(row,"left") and r <= size(row,"right")
    return s,l,r,w
def delta(a,b):
    return [x-y for x,y in zip(a,b,strict=True)]
def loo(x):
    return [mean(x[:i]+x[i+1:]) for i in range(len(x))]
def weighted(x,n):
    return sum(a*b for a,b in zip(x,n,strict=True))/sum(n)
def positive(x):
    return sum(v>0 for v in x)
def paired(rows):
    for r in rows:
        assert abs(rate(r,'left')-rate(r,'right')-rate(r,'gap'))<1e-10

raw,matched,detail,loc_rev,case_rev = [group(i) for i in (653,673,693,713,733)]
for rows in [raw,matched,detail,loc_rev,case_rev]:
    assert [r["case"] for r in rows]==[r["case"] for r in raw]
    paired(rows)
g = rates(raw)
gm = rates(matched)
gd = rates(detail)
assert len(g)==20
add(61,"Does a reported glimpse imply the same accuracy for two different judgments?",
    f"Among 20 people who reported a glimpse, accuracy for locating the masked word exceeded accuracy for identifying the uppercase interval by {100*mean(g):.1f} percentage points on average.",
    [f"Average location accuracy was {pct(mean(rates(raw,'left')))}.",
     f"Average case accuracy was {pct(mean(rates(raw,'right')))}.",
     f"Location won for {positive(g)} of 20 observers. The smallest margin was {pts(min(g))} points.",
     f"After dropping each person in turn, the average gap ranged from {pts(min(loo(g)))} to {pts(max(loo(g)))} points."],
    "Task blocks and stimulus requirements differed. Equal report labels need not represent equal experiences.")
shared=[support(r) for r in matched]
w=[c[-1] for c in shared]
change=delta(gm,g)
add(62,"How much of the word comparison survives a requirement for common stimulus settings?",
    f"Matching contrast and mask delay leaves a mean location advantage of {100*mean(gm):.1f} percentage points. Matching increases the gap for {positive(change)} of 20 people.",
    [f"There were {sum(c[0] for c in shared)} observer-specific settings with both tasks represented.",
     f"Those cells contain {sum(c[1] for c in shared)} location and {sum(c[2] for c in shared)} case observations.",
     f"Taking the smaller count per cell gives {sum(w)} weight units per task, with {min(w)} to {max(w)} per person.",
     f"Weighting people by those units instead of equally gives {pts(weighted(gm,w))} points."],
    "Sharing a setting does not pair individual trials or eliminate the difference between tasks.")
wd=[support(r)[3] for r in detail]
add(63,"How much higher was case accuracy with reported detail than with a glimpse?",
    f"Across common settings, case accuracy averaged {pct(mean(rates(detail,'left')))} with reported detail and {pct(mean(rates(detail,'right')))} with a glimpse.",
    [f"The within-person detail advantage was positive in {positive(gd)} of 20 comparisons.",
     f"The median difference was {pts(median(gd))} points.",
     f"{sum(x<.05 for x in gd)} differences fell below five points, while {sum(x>.25 for x in gd)} exceeded 25 points.",
     f"Using the smaller cell counts as weights gives {pts(weighted(gd,wd))} points from {sum(wd)} weight units."],
    "People rated detail after making their choices. Conditioning on it does not establish a causal effect.")
baseline=delta(rates(detail,"right"),rates(matched,"right"))
shortcut=delta(gm,gd)
literal=delta(rates(matched,"left"),rates(detail,"left"))
assert max(map(abs,delta(delta(shortcut,literal),baseline)))<1e-9
add(64,"Can two matched contrasts be subtracted as though their shared glimpse baseline were identical?",
    f"The shortcut changes the implied mean difference by {pts(mean(baseline))} points. The two matches select different sets of shared conditions.",
    [f"Matching the location task with the case task gives {pct(mean(rates(matched,'right')))} for the case task given a glimpse.",
     f"Matching detail with glimpse trials gives {pct(mean(rates(detail,'right')))} for the same label.",
     f"The largest absolute difference between a person's two baseline estimates is {100*max(map(abs,baseline)):.2f} points.",
     f"The shortcut and direct differences give opposite signs for {sum(a*b<0 for a,b in zip(shortcut,literal))} of 20 people. A further {sum(b==0 and a!=0 for a,b in zip(shortcut,literal))} direct ties become nonzero."],
    "Neither subtraction supplies a three-way match. That requires returning to jointly shared trial settings.")

# Each table stores (positive outcome count, total) for each of two predictor values.
def counts(r):
    return tuple((num(r,k),size(r,k)) for k in ('left','right'))
def pooled(tabs,k):
    return sum(t[k][0] for t in tabs)/sum(t[k][1] for t in tabs)
def score(tabs):
    # Fit proportions on all other people and evaluate held-out squared probability error.
    def loss(y,n,p):return y*(1-p)**2+(n-y)*p**2
    base=[]; richer=[]; model=[]; null=[]
    for i,row in enumerate(tabs):
        train=tabs[:i]+tabs[i+1:]
        p=sum(y for t in train for y,n in t)/sum(n for t in train for y,n in t)
        conditional=[pooled(train,k) for k in (0,1)]
        denom=sum(n for y,n in row)
        v=sum(loss(y,n,p) for y,n in row)
        w=sum(loss(y,n,q) for (y,n),q in zip(row,conditional))
        base.append(v/denom);richer.append(w/denom);model.append(w);null.append(v)
    assert min(base+richer)>=0 and max(base+richer)<=1
    return mean(base),mean(richer),positive(delta(base,richer)),1-sum(model)/sum(null)
loc=[counts(r) for r in loc_rev]
case=[counts(r) for r in case_rev]
for k,tabs in zip(['left','right'],[loc,case]):
    for ((yes,_),(no,_)),r in zip(tabs,raw):
        assert yes+no==size(r,k) and yes==num(r,k)
add(65,"If the decision was correct, was a glimpse more likely to be reported?",
    "Yes for locating the word in the pooled data. For letter case, correct decisions were less likely to accompany a glimpse.",
    [f"In the location task, {pct(pooled(loc,0))} of correct responses and {pct(pooled(loc,1))} of incorrect responses accompanied a glimpse.",
     f"In the case task, the corresponding rates were {pct(pooled(case,0))} and {pct(pooled(case,1))}.",
     f"Across people, correct responses had higher glimpse rates for {positive(rates(loc_rev))} location observers and {positive(rates(case_rev))} case observers.",
     f"Reconstructing all 40 tables recovers exactly {sum(size(r,'left') for r in raw)} location and {sum(size(r,'right') for r in raw)} case glimpses."],
    "These are probabilities of reporting a glimpse given correctness. They cannot be substituted for the reverse conditional probabilities.")
a,b=rates(raw,'left'),rates(raw,'right')
err_same=list(map(abs,delta(a,b)))
err_others=list(map(abs,delta(loo(b),b)))
err_adjusted=list(map(abs,delta(delta(a,loo(g)),b)))
add(66,"Can one person's location score predict their own case score better than other people's case scores?",
    f"Using the person's location score unchanged gave {100*mean(err_same):.1f} points of mean absolute error. Using the other 19 people's mean case score gave {100*mean(err_others):.1f}.",
    [f"The other-person estimate was closer for {positive(delta(err_same,err_others))} of 20 observers.",
     f"Its worst absolute error was {100*max(err_others):.1f} points.",
     f"Subtracting the other observers' mean task gap from the person's own location score gave {100*mean(err_adjusted):.1f} points of mean absolute error.",
     f"The adjusted estimate beat the other-person mean for {positive(delta(err_others,err_adjusted))} observers."],
    "These leave-one-person-out comparisons reuse a previously analyzed dataset. The targets are observed rates with finite trial counts.")
s1,s2=score(loc),score(case)
add(67,"Does knowing correctness help predict a held-out person's glimpse reports?",
    "Yes on average. A forecast trained on the other 19 people had lower mean squared error when it used correctness as well as task identity.",
    [f"Location error changed from {s1[0]:.4f} to {s1[1]:.4f} with equal weight per person.",
     f"Case error changed from {s2[0]:.4f} to {s2[1]:.4f} with the same weighting.",
     f"Correctness reduced error for {s1[2]} location and {s2[2]} case observers out of 20 each.",
     f"Pooling held-out trials, the relative error reductions were {s1[3]:+.2%} for location and {s2[3]:+.2%} for case."],
    "Correctness may already carry information about stimulus strength. These are retrospective estimates of a report.")

# Grating data. Restrict cross-tabs to common participants with estimable rates.
rawg=group(753)
seen,matchg,present,tilt = [[r for r in group(i) if r['gap']] for i in [753,773,793,813]]
for rows in [seen,matchg,present,tilt]:
    assert len(rows)==19 and [r['case'] for r in rows]==[r['case'] for r in seen]
    paired(rows)
gtable=[counts(r) for r in seen]
gtotal=sum(n for t in gtable for _,n in t)
for i,((sy,sn),(uy,un)) in enumerate(gtable):
    assert sn+un==size(present[i],'left') and num(present[i],'left')==sn
    d=counts(tilt[i])
    assert sum(n for _,n in d)==un and sum(y for y,_ in d)==uy
missing=[r for r in rawg if not r['gap']]
assert len(missing)==1
assert (size(missing[0],'left'),size(missing[0],'right'),num(missing[0],'right'))==(0,2,2)
assert gtotal==7443
sg=rates(seen)
add(68,"How much could a missing observer contrast change the seen versus unseen accuracy gap?",
    f"Nineteen complete comparisons give {pts(mean(sg))} percentage points. Giving the remaining person any hypothetical seen accuracy from zero to one yields a 20-person gap from {pts((sum(sg)-1)/20)} to {pts(sum(sg)/20)} points.",
    [f"The complete comparisons cover {gtotal:,} target-present trials.",
     "The incomplete observer supplied two correct unseen answers and no seen answer.",
     f"Pooled unseen accuracy is {pooled(gtable,1):.4%} for complete cases and {(sum(t[1][0] for t in gtable)+2)/(sum(t[1][1] for t in gtable)+2):.4%} with those two responses.",
     f"The average complete-case gap stays at or above {pts(min(loo(sg)))} points across all single-person omissions."],
    "The bound holds the two observed unseen choices fixed. The missing seen rate is a hypothetical quantity with no trials behind it.")
sy,sn,uy,un=[sum(v) for v in zip(*[(a,b,c,d) for ((a,b),(c,d)) in gtable])]
assert sy<sn and uy>0
add(69,"Does a correct tilt choice establish a report of seeing the grating?",
    f"No. Across {gtotal:,} target-present trials in 19 complete observers, {uy:,} of {sy+uy:,} correct choices were followed by unseen reports. Seen reports followed {sn-sy} of {gtotal-sy-uy:,} incorrect choices.",
    [f"Pooled accuracy among seen trials was {sy:,} of {sn:,} ({pct(sy/sn)}).",
     f"Pooled accuracy among unseen trials was {uy:,} of {un:,} ({pct(uy/un)}).",
     f"Among correct choices the seen fraction was {pct(sy/(sy+uy))}. Among errors it was {pct((sn-sy)/(gtotal-sy-uy))}.",
     f"At least one correct unseen trial occurred in {sum(t[1][0]>0 for t in gtable)} observers and a seen error occurred in {sum(t[0][0]<t[0][1] for t in gtable)}."],
    "These counterexamples concern recorded answers. A correct tilt can arise by guessing and the subsequent visibility report can be fallible.")
gmatch=rates(matchg)
weights=[support(r)[3] for r in matchg]
diff=delta(gmatch,sg)
add(70,"Could the grating accuracy gap disappear when the compared trials share the same display settings?",
    f"All {positive(gmatch)} complete observers retained a positive gap. The mean changed from {pts(mean(sg))} to {pts(mean(gmatch))} percentage points.",
    [f"The shared cells supplied {sum(weights):,} units of matched weight on each side.",
     f"The smallest matched gap was {pts(min(gmatch))} points.",
     f"Weighting people by the matched counts gave a gap of {pts(weighted(gmatch,weights))} points.",
     f"Matching enlarged {positive(diff)} gaps and reduced {positive([-x for x in diff])}. The largest absolute change was {100*max(map(abs,diff)):.2f} points."],
    "Matching uses session, block, contrast and physical tilt. It leaves attention, choice history and reporting thresholds uncontrolled.")
pr=[counts(r) for r in present]
fa,nt=sum(t[1][0] for t in pr),sum(t[1][1] for t in pr)
hit=sn/gtotal
alarm=fa/nt
assert sum(t[0][0] for t in pr)==sn
add(71,"When someone reported seeing a grating, how often was it present?",
    f"In the archived mix of present and absent trials, {pct(sn/(sn+fa))} of seen reports came from target-present trials. This percentage depends on the target frequency.",
    [f"The pooled hit rate was {pct(hit)} across {gtotal:,} present trials.",
     f"The false-alarm rate was {pct(alarm)} across {nt:,} absent trials.",
     f"With equal frequencies and unchanged rates the predicted fraction of real targets among seen reports is {pct(hit/(hit+alarm))}.",
     f"At a hypothetical 10% target frequency with the same rates it falls to {pct(hit/(hit+9*alarm))}."],
    "The changed frequencies are arithmetic scenarios. Participants may change their decision thresholds if target frequency changes.")

balanced=[(rate(r,'left')+rate(r,'right'))/2 for r in tilt]
dl=sum(size(r,'left') for r in tilt)
dr=sum(size(r,'right') for r in tilt)
assert dl+dr==un
majority=sum(max(size(r,'left'),size(r,'right')) for r in tilt)
add(72,"Could always choosing one side account for the observed unseen tilt accuracy?",
    f"Always choosing one side gives exactly 50% balanced accuracy. The observed equal-person, equal-direction mean was {pct(mean(balanced))}.",
    [f"Unseen trials contained {dl:,} left and {dr:,} right tilts. A fixed global majority choice scores {pct(max(dl,dr)/un)} without balancing.",
     f"Even selecting each person's majority side after seeing the counts would score {pct(majority/un)} on the unbalanced trials.",
     f"{sum(x>.5 for x in balanced)} of 19 balanced scores exceeded 50%.",
     f"Leaving one observer out at a time gave means between {pct(min(loo(balanced)))} and {pct(max(loo(balanced)))}."],
    "The 50% benchmark concerns a fixed strategy's expected balanced accuracy. Sampling variation, partial information and intermittent seeing remain possible.")
ba=mean(balanced)
def mixture(high):
    f=(ba-.5)/(high-.5)
    assert 0<=f<=1 and abs((1-f)*.5+f*high-ba)<1e-12
    return pct(f)
add(73,"Could a few fully informed choices explain the average accuracy on unseen trials?",
    f"Yes. Giving perfectly informed choices {mixture(1)} of the weight and guessing the rest reproduces the {pct(ba)} balanced mean.",
    [f"With 90% accuracy in the informed component its required weight is {mixture(.9)}.",
     f"At 75% accuracy the required weight is {mixture(.75)}.",
     f"Using the complete sample's mean seen accuracy of {pct(mean(rates(seen,'left')))} gives {mixture(mean(rates(seen,'left')))}.",
     f"A homogeneous rule with success probability {pct(ba)} on every weighted observation also reproduces the mean, with no intermittent component."],
    "The latent components are constructed alternatives. Matching a balanced average alone cannot identify their biological origin or actual frequency.")
rev=[((a,a+c),(b-a,b-a+d-c)) for (a,b),(c,d) in gtable]
z=score(rev)
assert all(n>0 for r in rev for y,n in r)
add(74,"How well does tilt correctness predict a different person's visibility reports?",
    f"Using the other 18 observers to learn separate seen rates for correct and incorrect choices reduced pooled squared probability error by {z[3]:.1%} relative to using one seen rate.",
    [f"With equal person weights the baseline mean squared error was {z[0]:.4f}.",
     f"With correctness available the mean squared error was {z[1]:.4f}.",
     f"Error fell in {z[2]} of 19 held-out cases.",
     f"Even an in-sample rule choosing the majority report separately for correct and wrong trials misses {sum(min(y,n-y) for y,n in [(sy,sy+uy),(sn-sy,gtotal-sy-uy)]):,} of {gtotal:,} reports."],
    "The relationship is descriptive. The orientation decision preceded the seen report and may itself influence how that report is made.")

# Exchange a seen-correct and unseen-wrong label, keeping both report totals fixed.
def need(y,n,z,m):
    k=ceil((y*m-z*n)/(n+m))
    assert 0<k<=min(y,m-z)
    assert (y-k)*m <= (z+k)*n and (y-k+1)*m > (z+k-1)*n
    return k
swaps=need(sy,sn,uy,un)
individual=[need(a,b,c,d) for (a,b),(c,d) in gtable]
add(75,"How many adversarial changes of visibility labels erase the tilt accuracy advantage?",
    f"For the pooled table the minimum is {swaps} exchanges, changing {2*swaps:,} reports while keeping seen and unseen totals fixed.",
    [f"One fewer exchange still leaves a gap of {pts((sy-swaps+1)/sn-(uy+swaps-1)/un)} points.",
     f"At the minimum the gap is {100*((sy-swaps)/sn-(uy+swaps)/un):+.4f} points.",
     f"Erasing every individual's advantage separately takes {sum(individual)} exchanges in total.",
     f"After those individual exchanges, the pooled gap remains {pts((sy-sum(individual))/sn-(uy+sum(individual))/un)} points because the two groups weight people differently."],
    "Each exchange swaps the report labels of one correct seen choice and one incorrect unseen choice. This is a worst-case sensitivity calculation, with no claim that anyone mislabeled a trial.")

# Five-person EEG subset, same retained pairs across all archived summaries.
eeg={start:group(start,5) for start in range(833,893,5)}
ns=[size(x,'left') for x in eeg[833]]
for rows in eeg.values():
    paired(rows)
    assert ns==[size(x,'left') for x in rows]==[size(x,'right') for x in rows]
    assert [r['case'] for r in rows]==[r['case'] for r in eeg[833]]
    assert all('selected 20 matched pairs' in r['detail'] for r in rows)
assert sum(ns)==50
add(76,"How evenly do the five people contribute to the matched EEG comparison?",
    f"Screening left {sum(ns)} of the original 100 matched pairs. The largest contribution was {max(ns)} pairs and the smallest was {min(ns)}.",
    [f"The two largest contributors supplied {pct(sum(sorted(ns)[-2:])/sum(ns))} of retained pairs.",
     f"The smallest contributor carries {pct(min(ns)/sum(ns))} of pair weight and {pct(1/len(ns))} of equal-person weight.",
     f"Requiring at least ten pairs per person leaves {sum(n>=10 for n in ns)} people with {sum(n for n in ns if n>=10)} pairs.",
     f"Across all {len(eeg)} window and signal combinations the same 50 pairs are represented. Summing those repeated counts would give {sum(ns)*len(eeg)}."],
    "This EEG subset overlaps the grating data. The hypothetical ten-pair rule changes which people remain.")
pre,early,late=[rates(eeg[i]) for i in [833,853,873]]
front=rates(eeg[858])
add(77,"Can we localize an early seen-report contrast to posterior electrodes alone?",
    f"At 100–250 ms the mean seen-minus-unseen voltage was {fmt(mean(early))} microvolts posteriorly and {fmt(mean(front))} frontally. The two means are close.",
    [f"Posterior differences were positive in {positive(early)} people. Frontal differences were positive in {positive(front)}.",
     f"The posterior-minus-frontal difference averaged {fmt(mean(delta(early,front)))} microvolts across people.",
     f"Weighting by retained pairs changes that regional difference to {fmt(weighted(delta(early,front),ns))} microvolts.",
     f"Subtracting each person's regional contrast from −100 to 0 ms gives an early adjusted difference of {fmt(mean(delta(delta(early,front),delta(pre,rates(eeg[838])))))} microvolts."],
    "These scalp averages do not identify a neural source. Similar group means do not establish equivalence.")
c0,c1,c2=[rates(eeg[i]) for i in [843,863,883]]
dc=delta(c1,c0)
assert all(x<0 for x in c1)
add(78,"Does correcting for pretarget activity preserve the sign of the early EEG correlation result?",
    f"No. The early posterior correlation difference averaged {fmt(mean(c1))} before subtraction and {fmt(mean(dc))} after subtracting the pretarget contrast.",
    [f"The mean pretarget correlation difference was {fmt(mean(c0))}.",
     f"Before subtraction all {len(c1)} differences were negative. Afterward {sum(x<0 for x in dc)} remained negative.",
     f"Excluding the person with just one retained pair gives {fmt(mean(x for x,n in zip(dc,ns) if n>1))} after subtraction.",
     f"Leaving out one person in turn gives adjusted means between {fmt(min(loo(dc)))} and {fmt(max(loo(dc)))}."],
    "The 100–250 ms and pretarget comparisons use the same people. Correlation can reflect common sources, reference choices and noise.")
def predict_pairs(rows):
    # Label the smaller group-mean signal as seen when training agrees. Compare
    # with a threshold classification of each signal without its mate.
    l,r=rates(rows,'left'),rates(rows,'right')
    wins=total=both=0
    for i,(x,y) in enumerate(zip(l,r)):
        a,b=loo(l)[i],loo(r)[i]
        direction=1 if a>b else -1
        threshold=(a+b)/2
        assert a!=b and x!=y and x!=threshold and y!=threshold
        wins+=int((x-y)*direction>0)
        correct=int((x-threshold)*direction>0)+int((y-threshold)*direction<0)
        total+=correct
        both+=int(correct==2)
    return wins,total,both
p0,p1,p2=[predict_pairs(eeg[k]) for k in (843,863,883)]
add(79,"Does recognizing the order of two EEG averages allow an observer to label either average alone?",
    f"At 100–250 ms the sign learned from the other four people correctly ordered {p1[0]} of 5 seen/unseen correlation pairs. A midpoint threshold classified {p1[1]} of 10 separate averages correctly.",
    [f"The early midpoint rule correctly assigned both labels for {p1[2]} of 5 people.",
     f"At −100 to 0 ms the ranking rule got {p0[0]} of 5 pairs right and the threshold got {p0[1]} of 10 labels right.",
     f"At 300–500 ms those scores were {p2[0]} of 5 pairs and {p2[1]} of 10 labels.",
     f"A rule assigning the same label to every average gets {len(c1)} of {2*len(c1)} right by construction."],
    "These are averages already grouped by each person's report. These scores do not measure single-trial decoding or predict an unobserved experience.")

def witnesses(n,x,y):
    # Given group means x<y of two bounded arrays, least and greatest number
    # of pairwise inequalities x_i<y_i. Build both witnesses explicitly.
    assert -1<=x<y<=1
    d=n*(y-x)
    k=ceil(d/2)
    assert 2*(k-1)<d<=2*k
    lo,hi=max(n*y-k,-(n-k)),min(n*x+k,n-k)
    assert lo<=hi
    T=(lo+hi)/2
    tie=[T/(n-k)]*(n-k) if k<n else []
    a=[(n*x-T)/k]*k+tie
    b=[(n*y-T)/k]*k+tie
    for l,r,c in ((a,b,k),([x]*n,[y]*n,n)):
        assert max(map(abs,l+r))<=1+1e-12
        assert abs(mean(l)-x)<1e-12 and abs(mean(r)-y)<1e-12
        assert sum(v<w for v,w in zip(l,r))==c
    return k
bounds=[witnesses(n,rate(r,'left'),rate(r,'right')) for n,r in zip(ns,eeg[863])]
add(80,"How many trial pairs must share the direction of the five early EEG correlation averages?",
    f"Each person's average correlation is lower for seen trials. Yet anywhere from {sum(bounds)} to {sum(ns)} pairs could follow that direction given just those means and the correlation range.",
    [f"With one difference limited to two correlation units, each person needs at least the total unseen-minus-seen difference divided by two, rounded up. The five minima sum to {sum(bounds)}.",
     f"A construction concentrating each person's entire difference into the minimum number of pairs preserves all ten means and leaves {sum(ns)-sum(bounds)} ties.",
     f"Giving every pair its person's two means also preserves all ten means and makes all {sum(ns)} differences negative in the seen-minus-unseen convention.",
     f"Increasing the number of nonzero pairs one at a time yields {sum(ns)-sum(bounds)+1} distinct possible counts."],
    "The constructions are hypothetical arrays of bounded correlations. Raw paired recordings and other constraints may narrow this interval.")
# Verify the construction for every k above the lower bound.
poss={0}
for r,n,kmin in zip(eeg[863],ns,bounds):
    counts_ok=set()
    x,y=rate(r,'left'),rate(r,'right')
    for k in range(kmin,n+1):
        T=(max(n*y-k,-(n-k))+min(n*x+k,n-k))/2
        t=[T/(n-k)]*(n-k) if k<n else []
        a=[(n*x-T)/k]*k+t
        b=[(n*y-T)/k]*k+t
        assert max(map(abs,a+b))<=1+1e-12 and abs(mean(a)-x)<1e-12 and abs(mean(b)-y)<1e-12
        counts_ok.add(sum(v<w for v,w in zip(a,b)))
    poss={j+i for j in counts_ok for i in poss}
assert poss==set(range(sum(bounds),sum(ns)+1))

if __name__=='__main__':
    assert len(records)==20
    (HERE/'questions.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print("Human report reanalysis passed 20 questions and 80 checks.")

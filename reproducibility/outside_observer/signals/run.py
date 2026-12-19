"""Synthetic sensory and reporting examples. Python 3.10+, no third-party packages."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, factorial, prod
from pathlib import Path
import json

rows = []
def phase(n, question, answer, checks, limit):
    """Each published check has a separately asserted expected result."""
    assert n == 41 + len(rows) and question.endswith('?') and len(checks)==4
    for value, expected, text in checks:
        if value != expected:
            raise AssertionError((n,text,value,expected))
    rows.append(dict(n=n, question=question, answer=answer,
                     checks=[s for _,_,s in checks],limit=limit))

# t, c, y are binary indicators of during, contact and salt.
def interaction(nuisance,S,U):
    def response(t,c,y):
        terms=(1,t,c,y,t*c,t*y,c*y)
        return sum(x*z for x,z in zip(terms,nuisance))+(S+U)*t*c*y
    return sum((-1)**(3-t-c-y)*response(t,c,y) for t,c,y in product([0,1],repeat=3))

phase(41,'What survives when we compare contact with approach across timing and salt conditions?',
      'Take contact minus approach, then during minus late, then salt minus blank. This isolates W = S + U. A sensory shift S and a reporting shift U specific to contact during salt enter with equal weight.',[
      (interaction([0]*7,4,0),4,'A four-point sensory change alone gives four points.'),
      (interaction([0]*7,0,4),4,'A four-point reporting change alone gives the same four points.'),
      (interaction([0]*7,4,-4),0,'Opposite four-point changes cancel.'),
      (sum(interaction(x,4,-1)==3 for x in product([-2,2],repeat=7)),128,
       'All 128 sign patterns for the seven background terms leave 4 − 1 = 3.')],
      'Any unmeasured process specific to the same three-way combination also survives.')

def report(cue,opposite,other):
    assert cue+opposite+other==100
    return cue-opposite, F(100*(cue-opposite),cue+opposite)
neutral=report(40,40,20)
lost=report(40,20,40)
swap=report(50,30,20)
phase(42,'Could a higher directional score come entirely from people ceasing to choose the opposite side?',
      'Yes. With 100 answers split between the cue side, opposite side and other responses, a score can rise while the cue count stays at 40.',[
      (neutral,(0,0),'The starting split 40, 40, 20 gives zero on both scoring rules.'),
      (lost[0],20,'Moving 20 opposite answers to other gives a 20-point gap across all reports.'),
      (lost[1],F(100,3),'The gap among the 60 side choices alone is 33⅓ points.'),
      (swap,(20,25),'Moving ten opposite answers to the cue instead gives the same overall gap but only 25 points among side choices.')],
      'Both scores collapse categories. Preserve each response type and the number of valid reports.')

def shares(s,u):
    # Fraction 3/4 choosing a side. The background score is 8.
    k=8+s+u
    return F(3*(100+k),800),F(3*(100-k),800),F(1,4)
def subdivide(p,high):
    return tuple(x*z for x,r in zip(p,high) for z in [r,1-r])
first=shares(0,5)
second=shares(10,-5)
confidence=[F(4,5),F(3,5),F(1,5)]
split=subdivide(first,confidence)
phase(43,'Does asking for confidence automatically separate a sensory change from a reporting change?',
      'No. If confidence depends only on the answer already given, two explanations can agree on every answer and confidence combination.',[
      (first,(F(339,800),F(261,800),F(1,4)),'At S = 0 and U = 5, the three answer shares are 42.375%, 32.625% and 25%.'),
      (second,first,'At S = 10 and U = −5, the three shares are identical.'),
      (split,subdivide(second,confidence),'High confidence rates of 80%, 60% and 20% within each category leave all six shares identical.'),
      (split[0]-subdivide(second,[F(3,5),*confidence[1:]])[0],F(339,4000),
       'If the cue-specific high confidence rate changes from 80% to 60%, one joint share differs by 8.475 percentage points.')],
      'The last change is hypothetical. It needs independent evidence that confidence responds differently to the two causes.')

def likelihood(counts,p):
    return F(factorial(sum(counts)),prod(factorial(n) for n in counts))*prod(x**n for x,n in zip(p,counts))
def posterior(prob,x,y):
    return prob*x/(prob*x+(1-prob)*y)
small=[(i,j,8-i-j) for i in range(9) for j in range(9-i)]
ls=[likelihood(c,first) for c in small]
lt=[likelihood(c,second) for c in small]
phase(44,'Can a larger sample decide between the two explanations if every predicted response probability agrees?',
      'No. The likelihood ratio stays one. A preference for either explanation then comes from the starting assumptions.',[
      ((len(ls),sum(ls)),(45,1),'All 45 count patterns for eight independent answers carry total probability one.'),
      (sum(x==y for x,y in zip(ls,lt)),45,'Each pattern has exactly the same probability under both explanations.'),
      (likelihood([43,32,25],first)/likelihood([43,32,25],second),1,'A 100-answer example also gives odds multiplier one.'),
      ([posterior(f,ls[4],lt[4]) for f in (F(1,4),F(3,4))],[F(1,4),F(3,4)],'Prior probabilities 25% and 75% stay at their starting values for the same pattern.')],
      'This argument applies to draws from identical laws. Another measurement could break the tie.')

def changes(bound):
    possible=[(11-v)-(5-u) for u,v in product(range(-5,6),repeat=2) if abs(v-u)<=bound]
    return min(possible),max(possible)
phase(45,'Can two sessions reveal the change in S even if neither reveals its level?',
      'Yes, if reporting bias stays fixed. For scores of 5 and 11, the observed change is six points. The inferred sensory change depends on how much reporting can drift.',[
      (changes(0),(6,6),'A common bias gives a six-point sensory increase.'),
      (changes(2),(4,8),'Allowing two points of drift gives a four-to-eight-point increase.'),
      (changes(6),(0,12),'At six points of permitted drift, no sensory change also fits.'),
      (changes(10),(-4,16),'Two separately bounded biases between −5 and 5 permit a sensory decrease of four or an increase of sixteen.')],
      'These are exact extrema on an illustrative integer menu. No stability bound was estimated from people.')

def inverse(w,m,a,b):
    if a==b:return None
    s=F(m-b*w,a-b)
    return s,w-s
phase(46,'Which second reading can separate S from U?',
      'For M = aS + bU with known gains and W = S + U, the formula S = (M − bW)/(a − b) works when a and b differ.',[
      (inverse(5,10,2,2),None,'The duplicate M = 2W makes the denominator zero.'),
      (inverse(5,6,1,F(1,2)),(7,-2),'W = 5 and M = 6 give S = 7 and U = −2 at gains 1 and ½.'),
      (inverse(5,9,1,-1),(7,-2),'An opposite-sign channel M = S − U also recovers that pair.'),
      (sum(inverse(s+u,2*s-u,2,-1)==(s,u) for s,u in product(range(21),range(-5,6))),231,
       'Gains 2 and −1 recover all 231 integer test pairs.')],
      'A mathematical channel with different gains is a design requirement. These gains are assumed.')

# Use two known input pairs for calibration, with no unknown offset.
def calibrate(r,s):
    x,y,m=r
    u,v,n=s
    d=x*v-y*u
    if not d:return None
    return F(m*v-n*y,d),F(n*x-m*u,d)
phase(47,'Can a control that changes S and U together calibrate the second channel?',
      'Only changing them in a fixed proportion leaves many possible gains. Two known, nonparallel changes are sufficient in a linear model without an offset.',[
      (calibrate((2,2,3),(4,4,6)),None,'Doubling both inputs from (2, 2) to (4, 4) adds no independent equation.'),
      ([2*a+2*b for a,b in [(1,F(1,2)),(F(1,2),1)]],[3,3],'Swapping gains 1 and ½ preserves the first calibration output of 3.'),
      (calibrate((2,2,3),(2,0,2)),(1,F(1,2)),'An additional known input (2, 0) with output 2 identifies gains 1 and ½.'),
      (calibrate((2,2,3),(2,-2,1)),(1,F(1,2)),'Opposing changes (2, −2) with output 1 give the same calibration.')],
      'Known latent inputs are hypothetical here. Assigning the labels by assumption would make calibration circular.')

def span(s):
    return minmax([a*s+b*(5-s) for a,b in product([F(9,10),F(11,10)],[F(2,5),F(3,5)])])
def minmax(z):
    return min(z),max(z)
phase(48,'How much can uncertain calibration widen a seemingly exact result?',
      'At W = 5 and M = 6, allowing a from 0.9 to 1.1 and b from 0.4 to 0.6 changes a nominal S of 7 into the interval from 40/7 to 10 when |U| ≤ 5.',[
      (inverse(5,6,1,F(1,2))[0],7,'The midpoint gains give seven.'),
      (max(span(i)[1] for i in (0,5)),F(11,2),'For S between zero and five the largest possible M is 5.5, below six.'),
      (span(F(40,7))[1],6,'Above five, the maximum 0.7S + 2 first reaches six at S = 40/7.'),
      (span(10),(6,9),'The minimum 0.3S + 3 reaches six at S = 10, the last permitted value.')],
      'The endpoint calculation assumes independent continuous gain intervals and exact readings. U changes sign at S = 5.')

def capped(s,u):
    return min(8,2*s+u)
slab=[s for s in range(11) if capped(s,5-s)==8]
phase(49,'Can a sensor with different gains lose that advantage near its upper limit?',
      'Yes. A sensor that reports the smaller of 8 and 2S + U cannot separate several states after saturation.',[
      (inverse(5,12,2,1),(7,-2),'Without saturation a reading of 12 with W = 5 identifies S = 7.'),
      (capped(7,-2),8,'Saturation replaces 12 by 8.'),
      (slab,list(range(3,11)),'With W = 5 and |U| ≤ 5, every integer S from 3 through 10 now fits.'),
      (inverse(5,8,2,1)[0],3,'Ignoring saturation would return the lower endpoint 3, four points below the planted value.')],
      'The ceiling and gains are illustrative. A real response curve needs checks over its whole range.')

def measured(s,u,offset):return 2*s+u+offset
base=measured(1,2,3)
test=measured(7,-2,3)
phase(50,'What can paired measurements recover when a sensor has an unknown zero?',
      'A constant additive offset cancels in the difference between two occasions. An offset that changes between readings can mimic a sensory change.',[
      ((base,test),(7,15),'A fixed offset of three changes the two readings to 7 and 15.'),
      (inverse(5,test,2,1)[0],10,'Ignoring the offset in the second session gives 10 instead of 7.'),
      (inverse(5-3,test-base,2,1),(6,-4),'Using changes in both readings recovers the true changes of +6 in S and −4 in U.'),
      (inverse(2,measured(7,-2,5)-base,2,1)[0],8,'Raising the second offset to five inflates the estimated change from six to eight.')],
      'Differencing still needs stable gains, and gives no absolute level without a reference.')

def curved(s,u):return 2*s+u+F(s*u,4)
phase(51,'Can a calibration look perfect on separate inputs and fail as soon as they occur together?',
      'Yes. A hidden interaction SU/4 vanishes whenever either cause is absent. Separate calibrations cannot see it.',[
      (sum(curved(s,0)==2*s for s in range(11)),11,'All eleven pure sensory checks from 0 to 10 agree with gain 2.'),
      (sum(curved(0,u)==u for u in range(-5,6)),11,'All eleven pure reporting checks agree with gain 1.'),
      (curved(4,2),12,'The mixed pair (4, 2) yields 12 where the additive law predicts 10.'),
      (inverse(6,curved(4,2),2,1),(6,0),'A linear decoder announces S = 6 and U = 0, assigning the reporting component to sensation.')],
      'This constructed interaction motivates checking mixed inputs in a separate calibration set.')

# Hard measurement errors, followed by stochastic repeatability examples.
def worst(a,b):
    return max(abs(inverse(5+e,7*a-2*b+d,a,b)[0]-7) for e,d in product([-1,1],repeat=2))
phase(52,'How strongly can one point of error in each reading distort the recovered value?',
      'For W = S + U and M = aS + bU, the largest absolute error before clipping is (1 + |b|)/|a − b| when both errors are individually bounded by one.',[
      (worst(1,0),1,'A direct S channel leaves at most one point of error.'),
      (worst(1,F(1,2)),3,'Gains 1 and ½ allow three points of error.'),
      (worst(1,F(9,10)),19,'Nearly equal gains 1 and 0.9 allow nineteen points of error.'),
      (worst(1,-1),1,'Opposite unit gains average the two noisy readings and restore a one-point bound.')],
      'These are worst cases over all four simultaneous error corners. The bounds can exceed the range of plausible S.')

def majority(n,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(n//2+1,n+1))
p=F(3,4)
phase(53,'Do repeated votes improve a fallible decision if the errors can be shared?',
      'The same 75% accuracy per answer allows different majority accuracies. Sharing an error across an entire block removes the gain from majority voting.',[
      (majority(3,p),F(27,32),'Three independent votes are correct 27 times in 32 in expectation.'),
      (majority(5,p),F(459,512),'Five independent votes raise that chance to 459/512.'),
      (sum(prob for correct,prob in [(0,1-p),(5,p)] if correct>=3),p,'Five exact copies of one vote remain 75% correct.'),
      ((majority(5,p)+p)/2,F(843,1024),'If half the blocks copy one vote and half are independent, five-vote accuracy becomes 843/1024.')],
      'These probabilities assume a known accuracy against a labelled target. Agreement on repeated reports alone cannot supply that label.')

def average(xs):return sum(xs,F(0))/len(xs)
def risk(design):
    # Each raw error is a fair sign. W and M errors may be correlated.
    return average([(inverse(5+u,12+v,2,1)[0]-7)**2 for u,v in design])
same=[(-1,-1),(1,1)]
opposite=[(a,-b) for a,b in same]
phase(54,'Can sharing an error across two different measurements ever help?',
      'Yes. For W = S + U and M = 2S + U the inverse is S = M − W. A common additive error cancels, while errors of opposite sign reinforce each other.',[
      (risk(same),0,'Matched errors of +1 or −1 give zero squared error after subtraction.'),
      (risk(list(product([-1,1],repeat=2))),2,'Independent fair signs give mean squared error two.'),
      (risk(opposite),4,'Opposite signs give mean squared error four.'),
      (risk(same+same+same+opposite),1,'Three equally weighted matched blocks per opposite block give mean squared error one.')],
      'Error sharing helps this subtraction but can harm a vote. The joint error law matters for each estimator.')

def allocation(n,other=16):
    return F(1,n)+F(other,20-n)
best=min(range(1,20),key=allocation)
phase(55,'Where should twenty independent readings go when one channel is noisier?',
      'When recovering S by subtracting two means, the simulated minimum variance uses four readings of W and sixteen of M. Their single-reading variances are 1 and 16.',[
      (allocation(10),F(17,10),'An equal split gives variance 1.70.'),
      ((best,allocation(best)),(4,F(5,4)),'Searching all 19 nonempty splits finds a minimum of 1.25 at 4 and 16.'),
      ((allocation(3),allocation(5)),(F(65,51),F(19,15)),'The two neighboring allocations give 65/51 and 19/15, both higher.'),
      (min(range(1,20),key=lambda i:allocation(i,1)),10,'With equal variances the same search chooses ten per channel.')],
      'The example requires equal costs, independent errors and stable means. It gives no participant count recommendation.')

def locate(measured_M,pool):
    path=[]
    while len(pool)>1:
        cutoff=pool[len(pool)//2]
        side=measured_M>=5+cutoff
        path.append(side)
        pool=[x for x in pool if (x>=cutoff)==side]
    return tuple(path),pool[0]
pool=list(range(11))
answers=[locate(2*x+(5-x),pool) for x in pool]
phase(56,'Can yes-or-no readings resolve a magnitude without a continuous display?',
      'With W fixed at 5, an exact threshold comparison on M = 2S + U = 5 + S can distinguish all eleven integer values of S from zero through ten in at most four adaptive questions.',[
      (len({2*x+(5-x)>=10 for x in pool}),2,'Repeating one fixed threshold produces only two possible response patterns.'),
      (2**3,8,'Three binary answers can encode at most eight distinct outcomes, too few for eleven values.'),
      (max(len(path) for path,x in answers),4,'Repeatedly splitting the remaining ordered list at its middle takes four questions in the worst case.'),
      ([x for path,x in answers],pool,'Every one of the eleven hidden values is recovered exactly.')],
      'The simulated comparator must be calibrated and error-free with a stable hidden state. The latent S itself is never directly queried.')

missing=[F(100*(36+i),100) for i in range(21)]
other=[F(100*(42+i),100) for i in range(11)]
contrasts=[x-y for x,y in product(missing,other)]
phase(57,'Can missed answers reverse a comparison of cue-side reporting?',
      'Yes. Two synthetic groups each have 100 assigned trials. With no reason to assume why answers are missing, even the direction of the difference can remain open.',[
      (F(36,80)-F(42,90),F(-1,60),'Among recorded answers, 36/80 is about 1.67 percentage points below 42/90.'),
      (minmax(missing),(36,56),'Completing the first group’s twenty missing answers allows 36% to 56% cue choices.'),
      (minmax(other),(42,52),'Completing the second group’s ten missing answers allows 42% to 52%.'),
      ((len(contrasts),minmax(contrasts)),(231,(-16,14)),'All 231 missing-count combinations give differences ranging from −16 to +14 percentage points.')],
      'This bounds a binary report on assigned trials. An exposure that never happened is a different problem.')

# Two fixed strata with opposite changes in their sample shares.
scoreX=[F(3,10),F(9,10)]
scoreY=[F(2,10),F(8,10)]
def mix(scores,weight):return weight*scores[0]+(1-weight)*scores[1]
phase(58,'Can the pooled cue-side rate fall even if it rises within each observer group?',
      'Yes. If one comparison overweights the group with fewer cue choices, pooling can reverse both within-group results.',[
      (scoreX[0]-scoreY[0],F(1,10),'In the first group the rate rises from 20% to 30%.'),
      (scoreX[1]-scoreY[1],F(1,10),'In the second group the rate rises from 80% to 90%.'),
      ((mix(scoreX,F(9,10)),mix(scoreY,F(1,10))),(F(36,100),F(74,100)),
       'Using first-group weights of 90% in X and 10% in Y produces pooled rates of 36% and 74%.'),
      (average(scoreX)-average(scoreY),F(1,10),'Weighting both groups equally in both conditions recovers the ten-point rise.')],
      'Fixed group weights define a target population. They cannot control unobserved differences inside each group.')

# A tie in a binary screen favors the first candidate, declared in advance.
screens=list(product([-1,1],repeat=4))
fresh=[ys[xs.index(max(xs))] for xs,ys in product(screens,repeat=2)]
phase(59,'How much can choosing the strongest of four noisy signals exaggerate evidence?',
      'Four simulated channels all have true effect zero. Choosing the largest estimate creates an expected apparent effect of 0.875 points that disappears in an independent repeat.',[
      (average([x[0] for x in screens]),0,'A channel chosen in advance averages zero over the 16 equiprobable patterns of independent errors of ±1 point.'),
      (sum(max(x)>0 for x in screens),15,'At least one estimate is positive in 15 of the 16 patterns.'),
      (average([max(x) for x in screens]),F(7,8),'Averaging the winning estimate gives 7/8 of a point.'),
      ((len(fresh),average(fresh)),(256,0),'Across 256 independent screen-and-repeat pairs, retesting the same winner gives mean zero.')],
      'These values depend on a symmetric two-value noise model. Reusing the original errors in the repeat would conceal the selection effect.')

# Four known gains on S, identical unit gain on U. Any two clean rows fix the line.
def channel_values(s,u,n):
    return tuple(i*s+u for i in range(1,n+1))
def decode(raw):
    options=set()
    for i,j in combinations(range(len(raw)),2):
        s=F(raw[j]-raw[i],j-i)
        u=raw[i]-(i+1)*s
        count=sum(x!=y for x,y in zip(channel_values(s,u,len(raw)),raw))
        if count<=1:options.add((s,u))
    return options
def faults():
    tested=0
    for s,u,index,error in product(range(11),range(-5,6),range(4),[-7,-1,1,7]):
        r=list(channel_values(s,u,4))
        r[index]+=error
        assert decode(r)=={(s,u)}
        tested+=1
    return tested
phase(60,'Can several calibrated channels repair one arbitrary corrupted reading?',
      'Yes in an exact linear model. With four known readings Mᵢ = iS + U at gains 1 through 4, any two clean readings determine the line. Two rival lines can agree at only one gain.',[
      (len(decode((5,9,15))),3,'Three readings 5, 9 and 15 admit three different lines if one value may be wrong.'),
      (decode((5,9,15,17)),{(4,1)},'Adding the fourth reading 17 identifies S = 4 and U = 1. The third reading should be 13.'),
      (faults(),1936,'All 1,936 tests across 121 hidden pairs, four damaged positions and four error sizes recover the original pair.'),
      (decode((5,9,16,21)),set(),'With two damaged values 16 and 21 replacing 13 and 17, no line explains three of these four readings.')],
      'One arbitrary corruption is correctable because any two sets of three clean positions overlap in at least two places. Shared bias, uncertain gains or errors on all four channels defeat this guarantee.')

def main():
    assert [r['n'] for r in rows]==list(range(41,61))
    assert len({r['question'] for r in rows})==20
    assert all(len(set(r['checks']))==4 for r in rows)
    out=Path(__file__).resolve().with_name('questions.json')
    out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Sensory and reporting models passed 20 questions and 80 checks.')
if __name__=='__main__':
    main()

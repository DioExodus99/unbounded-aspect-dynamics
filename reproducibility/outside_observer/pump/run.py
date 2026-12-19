"""Reproduce the physical questions with the standard library, Python 3.10+."""
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from math import isclose, log, sqrt
from pathlib import Path
import csv
import json

here = Path(__file__).resolve().parent
source = here.parent / 'inputs' / 'energy.tsv'
if sha256(source.read_bytes()).hexdigest() != 'c9cd7d0b1636ffd2d88c814423c4c4a007d391de0a033341fd3cfc4f6aa6e5eb':
    raise ValueError('Expected the 768-row UAD energy table from the study')
with source.open(encoding='utf-8') as stream:
    rows = {int(r['phase']): {k: float(v) for k, v in r.items()}
            for r in csv.DictReader(stream, delimiter='\t')}
if sorted(rows) != list(range(8640, 9408)):
    raise ValueError('Grid ID mismatch')
questions = []


def phase(n, question, answer, checks, limit):
    if n != len(questions) + 1 or len(checks) != 4:
        raise ValueError(n)
    for passed, text in checks:
        if not passed:
            raise AssertionError((n, text))
    questions.append(dict(n=n, question=question, answer=answer,
                          checks=[s for _, s in checks], limit=limit))


def near(x, y):
    return isclose(x, y, abs_tol=1e-8, rel_tol=1e-10)


def flows(p, u, v):
    """Cycle rate p, Na leak inward u, K leak outward v, all in fmol/s."""
    return 3*p-u, 2*p-v


def hidden(p):
    return p, 3*p-9, 2*p-4


# kJ per mol K, kJ per mol per mV, and pA per fmol/s of univalent ions.
R, F, scale = 0.00831446261815324, 0.09648533212, 96.48533212
ref = rows[9140]
G = ref['ATP_kJ_mol']


def drives(row, voltage=None):
    V = row['vm_mV'] if voltage is None else voltage
    RT = R*row['T_K']
    return RT*log(row['na_ratio']) - F*V, RT*log(row['k_ratio']) + F*V


dn, dk = drives(ref)
work = 3*dn + 2*dk
x, y = hidden(8), hidden(13)
a, b = flows(*x)
phase(1, 'Can two different pump rates produce exactly the same ion readings?',
      'Yes. The model gives the same net sodium and potassium flows at 8 and 13 femtomoles of cycles per second.',
      [(x == (8,15,12), 'At rate 8 the pump exports 24 fmol/s of sodium, with 15 fmol/s returning.'),
       (y == (13,30,22), 'At rate 13 the pump exports 39 fmol/s of sodium, with 30 fmol/s returning.'),
       (2*x[0]-x[2] == 2*y[0]-y[2] == 4, 'The net potassium influx is 4 fmol/s in both cases.'),
       (flows(*x) == flows(*y) == (9,4) and Q(a,b)==Q(9,4), 'Both net flow pairs give the same ratio of 9 sodium out to 4 potassium in.')],
      'This is a constructed pair using three sodium ions out and two potassium ions in per completed cycle. The leaks can differ.')

phase(2, 'What is the strongest lower bound from those net flows alone?',
      'The cycle rate is at least 3 fmol/s. The equations supply no finite upper bound.',
      [(Q(a,3)==3, 'Exporting 9 fmol/s of sodium requires at least 3 fmol/s of cycles.'),
       (Q(b,2)==2, 'Importing 4 fmol/s of potassium requires at least 2 fmol/s of cycles.'),
       (hidden(3)==(3,0,2) and hidden(Q(299,100))[1]<0, 'Rate 3 fits with zero sodium leak. Rate 2.99 would require a negative one.'),
       (flows(1,3,2)==(0,0) and min((1,3,2))>0, 'Adding any positive multiple of one cycle and leaks of three and two preserves both observations.')],
      'The bound allows zero leak. A measured limit on pump number, fuel delivery or turnover could supply a ceiling.')

forward = [r for r in rows.values() if r['ATP_kJ_mol'] > 3*drives(r)[0]+2*drives(r)[1]]
both = [r for r in forward if min(drives(r))>0]
phase(3, 'Does having enough ATP energy guarantee the proposed leaks can run downhill?',
      'No. In 109 of the 507 energetically favorable pump settings, potassium would move uphill through the proposed outward leak.',
      [(all(near(3*drives(r)[0]+2*drives(r)[1], r['total_work']) for r in rows.values()), 'Rebuilding the two ion energy changes reproduces all 768 archived cycle loads.'),
       (len(forward)==507 and all(r['forward_feasible'] for r in forward), 'Available energy strictly exceeds the load in 507 rows.'),
       (all(drives(r)[0]>0 for r in rows.values()), 'Passive inward sodium movement has a favorable sign throughout this grid.'),
       (len(both)==398 and sum(drives(r)[1]<0 for r in forward)==109, 'Only 398 rows allow forward pumping and both stipulated passive directions together.')],
      'The counts describe a designed grid. Average passive flow, coupling to another process and single molecular steps are different questions.')

cn, ck = drives(ref,0)
low, high, stall = -ck/F, cn/F, (3*cn+2*ck-G)/F
def admissible(z):
    i,j = drives(ref,z)
    return min(i,j,G-3*i-2*j)>0
phase(4, 'Which voltage range permits both leaks and forward pumping in phase 9140?',
      f'Both leaks can run downhill with forward pumping in an open interval from approximately {low:.2f} to {high:.2f} mV.',
      [(near(drives(ref,low)[1],0), 'The potassium driving force reaches zero at the lower boundary.'),
       (near(drives(ref,high)[0],0), 'The sodium driving force reaches zero at the upper boundary.'),
       (near(3*drives(ref,stall)[0]+2*drives(ref,stall)[1],G) and stall<low, f'The ATP balance changes sign at {stall:.2f} mV, outside this interval.'),
       (all(admissible(z)==(low<z<high) for z in range(-200,101)), 'A separate pass over 301 integer voltages agrees with the analytic interval.')],
      'This extrapolation holds the phase 9140 ratios and temperature fixed. It makes no recommendation about voltages for cells.')

def direction(r):
    return tuple(r[k] for k in ('root_sodium','root_potassium','root_electric'))
peers = [r for r in rows.values() if direction(r)==direction(ref)]
phase(5, 'Can the angle of the work budget tell us whether forward pumping is possible?',
      'The same spherical coordinates occur on both sides of the energy threshold.',
      [(len(peers)==4, 'Four original rows share the exact stored three-coordinate direction.'),
       (near(sum(s*s for s in direction(ref)),1), 'Their squared coordinates sum to one to rounding precision.'),
       (all(near(r['total_work'],work) for r in peers), f'All four require {work:.3f} kJ per mole of cycles.'),
       (sorted(r['ATP_kJ_mol'] for r in peers if r['forward_feasible'])==[50,60] and sorted(r['ATP_kJ_mol'] for r in peers if not r['forward_feasible'])==[0,40], 'The 50 and 60 kJ/mol supplies suffice. The 0 and 40 supplies fall short.')],
      'The missing variable is available ATP work. Reversibly encoding the three work shares cannot supply it.')

net = a*dn+b*dk
def losses(s):
    p,u,v=s
    return p*(G-work), u*dn+v*dk
dloss = [z-w for z,w in zip(losses(y),losses(x))]
phase(6, 'Where does the extra chemical power go when the observed flows stay fixed?',
      f'The pumping process loses an extra {dloss[0]:.2f} pW of free energy and the leaks dissipate another {dloss[1]:.2f} pW.',
      [(x[0]*G==400 and y[0]*G==650, 'At 50 kJ/mol the two ATP inputs are 400 and 650 picowatts.'),
       (all(near(net, s[0]*work-losses(s)[1]) for s in [x,y]), f'Both transport {net:.2f} pW net against the gradients.'),
       (all(near(sum(losses(s))+net,s[0]*G) for s in [x,y]), 'For each case, adding both losses to net transport gives back the chemical input.'),
       (min(dloss)>0 and near(sum(dloss),250), 'The increases are positive and sum to the full 250 pW difference.')],
      'This accounts for free energy at fixed gradients. It does not predict the reading of a heat sensor.')

def current(s):
    i,j=flows(*s)
    return (i-j)*scale
phase(7, 'Would a current meter distinguish the two rates?',
      'A meter isolating the ideal pump current would. A meter measuring only net charge flow would give identical values.',
      [(near(current(x),current(y)), f'The net outward current is {current(x):.2f} pA in both cases.'),
       (near(8*scale,771.88265696) and near(13*scale,1254.30931756), 'The separate pump currents would be 771.88 and 1,254.31 pA.'),
       (near(8*scale+482.4266606,13*scale), 'An unmeasured extra current of 482.43 pA could close that gap.'),
       (near(current(x)*0.07,(a-b)*ref['electrical_work']), f'The 70 mV potential difference accounts for {current(x)*.07:.2f} pW of the net transport work.')],
      'The net-current calculation counts two singly charged species. Other charge carriers or incomplete cycles would change it.')

phase(8, 'Would a total ATP power reading settle how much the pump spends?',
      'A total of 700 pW permits either example if other processes share the supply.',
      [(700-8*G==300, 'The slower pump leaves 300 pW for the rest of the system.'),
       (700-13*G==50, 'The faster pump leaves 50 pW.'),
       (700/G==14 and hidden(14)[1:]==(33,24), 'A nonnegative background and the measured flows give a feasible maximum of 14 fmol/s.'),
       ((700-100)/G==12 and (700-50)/G==13, 'An independent background bound of 50 to 100 pW narrows the rate to 12–13 fmol/s.')],
      'The total must cover the same time interval, and the energy per cycle must be known.')

slow = [8]*6
pulse = [8,13,8,13,8,13]
def inventories(ps):
    outside,inside = 0,0
    result=[]
    for p in ps:
        na,k=flows(*hidden(p))
        outside+=na
        inside+=k
        result.append((outside,inside))
    return result
phase(9, 'Can an entire series of inventory changes reveal a hidden burst?',
      'Six one-second windows hide three extra bursts when the compensating flows change at the same instants.',
      [([i+1 for i,p in enumerate(pulse) if p==13]==[2,4,6], 'The synthetic burst record reaches 13 fmol/s in the second, fourth and sixth windows.'),
       (inventories(pulse)==inventories(slow), 'Both cumulative ion records agree after every second.'),
       (inventories(pulse)[-1]==(54,24), 'Both records end with 54 fmol of net sodium export and 24 fmol of net potassium import.'),
       ((sum(pulse)-sum(slow))*G==750, 'The burst record consumes 750 extra picojoules of chemical energy.')],
      'The example assumes constant ATP work and sufficient reservoirs. A known delay in the leaks would constrain the construction.')

def dot(a,b):
    return sum(i*j for i,j in zip(a,b))
def sensitivity(c):
    return dot(c,(1,3,2))
coefs=list(product(range(-4,5), repeat=3))
blind=[c for c in coefs if sensitivity(c)==0]
phase(10, 'How can we screen a proposed meter before building it?',
      'For a reading A times cycles plus B times sodium leak plus C times potassium leak, calculate A + 3B + 2C. A zero result makes this circulation invisible.',
      [(len(blind)==27, 'Of 729 integer coefficient triples from −4 through 4, 27 are blind including the zero triple.'),
       (all(dot(c,y)-dot(c,x)==5*sensitivity(c) for c in coefs), 'Every reading difference for the two systems equals five times its sensitivity.'),
       (all(dot(c,x)==-a*c[1]-b*c[2] for c in blind), 'Each blind reading can already be calculated from the two net fluxes.'),
       (all(Q(dot(c,y)+a*c[1]+b*c[2],sensitivity(c))==13 for c in coefs if c not in blind), 'The other 702 meters recover the faster rate exactly in noiseless arithmetic.')],
      'The coefficients must be known and use compatible units. The fraction of blind triples depends on the chosen list.')

def radius(c, meter, net_na, net_k):
    return (meter+abs(c[1])*net_na+abs(c[2])*net_k)/abs(sensitivity(c))
err = Q(1,10)
direct = (0,1,0)
nearblind = (Q(31,10),-1,0)
phase(11, 'Is every meter that can distinguish the two systems equally useful?',
      'No. A small response to hidden activity magnifies measurement errors even when exact inversion is possible.',
      [(sensitivity(direct)==3, 'An independent sodium leak reading changes by three units for each extra unit of pumping.'),
       (radius(direct,Q(3,10),0,0)==err, 'With exact net sodium, a leak reading of 15 ± 0.3 gives 7.9 to 8.1 fmol/s.'),
       (sensitivity(nearblind)==err and dot(nearblind,y)-dot(nearblind,x)==Q(1,2), 'A meter reading 3.1 times the pump rate minus the sodium leak changes by only 0.5 across the pair.'),
       (radius(nearblind,Q(3,10),0,0)==3 and 2*3>13-8, 'The same ±0.3 reading error now gives a rate error of ±3, large enough for overlap.')],
      'These comparisons impose equal absolute precision. Rescaling an instrument normally rescales its errors too.')

def interval(flow, back, gain, back_err):
    return (Q(flow+back-back_err,gain),Q(flow+back+back_err,gain))
def intersect(one,two):
    lo,hi=max(one[0],two[0]),min(one[1],two[1])
    return None if lo>hi else (lo,hi)
na_span=interval(a,15,3,Q(3,10))
k_span=interval(b,12,2,Q(1,10))
phase(12, 'Can two individually plausible leak readings contradict each other?',
      'Yes. Empty overlap flags a problem in the records or the model, even when each meter alone permits a physical rate.',
      [(na_span==(Q(79,10),Q(81,10)), 'The sodium leak 15 ± 0.3 allows rates from 7.9 to 8.1 fmol/s.'),
       (intersect(na_span,k_span)==k_span==(Q(159,20),Q(161,20)), 'A potassium leak of 12 ± 0.1 narrows this to 7.95–8.05.'),
       (intersect(na_span,interval(b,Q(123,10),2,err))==(Q(81,10),)*2, 'A reading of 12.3 ± 0.1 leaves exactly one shared endpoint at 8.1.'),
       (intersect(na_span,interval(b,Q(124,10),2,err)) is None and interval(b,Q(124,10),2,err)[0]-na_span[1]==Q(1,20), 'At 12.4 ± 0.1 the intervals are separated by 0.05 fmol/s.')],
      'The test assumes exact net flows and treats both error limits as hard bounds. A contradiction does not identify the faulty channel.')

# Reverse the passive K direction using the first qualifying row in the original grid.
backward = next(r for r in forward if drives(r)[1]<0)
phase(13, 'Could a reversal of potassium leakage rule out the original net readings?',
      'Yes. If potassium can leak only inward while sodium also leaks inward, the two original net readings cannot coexist.',
      [(min(drives(backward))<0 and drives(backward)[0]>0,
        f'Grid phase {int(backward["phase"])} favors both inward sodium and inward potassium along passive paths.'),
       (Q(a,3)==3 and Q(b,2)==2 and Q(a,3)>Q(b,2), 'The net sodium export requires a rate of at least 3 while potassium import now limits it to at most 2.'),
       (flows(3,0,0)==(9,6), 'Allowing zero leakage, the smallest potassium import compatible with sodium export of 9 is 6.'),
       (flows(3,0,-1)==(9,7), 'A signed potassium leak of −1 gives a consistent alternative with potassium import of 7.')],
      'The altered setting is a thought experiment. Its observed fluxes are unspecified in the grid. Additional active pathways would change the bound.')

# The next questions test a *hypothesis* of proportional passive rates.
def D(z):
    return drives(ref,z)


def signal(z,p,curve=0):
    i,j=D(z)
    return flows(p,15*i/dn+curve*(i-dn)**2,12*j/dk)


def eliminate(z):
    na,k=z
    return 3*k-2*na


def fit(v1,v2,z1,z2):
    n1,k1=D(v1)
    n2,k2=D(v2)
    det=n1*k2-n2*k1
    if near(det,0):
        raise ValueError('Repeated drive')
    m1,m2=eliminate(z1),eliminate(z2)
    return (m1*k2-m2*k1)/(2*det), (m1*n2-m2*n1)/(3*det)


def restore(z,na,g):
    n,k=D(z)
    p=(na+g[0]*n)/3
    return p,2*p-g[1]*k


V=[-70,-50,-30,-90]
P=[8,7,9.25,10.5]
records=[signal(v,p) for v,p in zip(V,P)]
g=fit(*V[:2],*records[:2])
try:
    fit(-70,-70,records[0],signal(-70,10))
except ValueError:
    degenerate=True
else:
    degenerate=False
phase(14, 'Can changing the driving forces separate leaks from a changing pump?',
      'Yes, if both leak rates are proportional to their driving forces with fixed coefficients across conditions.',
      [(near(eliminate(signal(-70,8)),eliminate(signal(-70,19))), 'Three times net potassium minus twice net sodium cancels the pump rate, even when it changes from 8 to 19.'),
       (degenerate, 'Two readings at −70 mV give the same equation for the two leak coefficients.'),
       (near(dn*g[0],15) and near(dk*g[1],12), f'Combining −70 with −50 mV recovers coefficients {g[0]:.4f} and {g[1]:.4f} in flux per unit driving energy.'),
       (all(near(restore(v,s[0],g)[0],p) for v,s,p in zip(V[:2],records[:2],P[:2])), 'Substitution recovers separate pump rates of 8 and 7 fmol/s.')],
      'The voltages come from the archive. The flows were generated from the assumed response law.')

def largest_error(v1,v2):
    rates=[8,7]
    data=[signal(v1,8),signal(v2,7)]
    def errors(e):
        z1,z2=[(u[0]+a,u[1]+b) for u,a,b in zip(data,e[::2],e[1::2])]
        fitted=fit(v1,v2,z1,z2)
        return [restore(v,z[0],fitted)[0]-p for v,z,p in zip((v1,v2),(z1,z2),rates)]
    errmax=max(abs(z) for e in product([-.1,.1],repeat=4) for z in errors(e))
    columns=[errors([.1 if i==j else 0 for i in range(4)]) for j in range(4)]
    analytic=max(sum(abs(x) for x in row) for row in zip(*columns))
    return errmax,analytic


pairs={pair:largest_error(*pair) for pair in combinations(sorted(V),2)}
best=min(pairs,key=pairs.get)
worst=max(pairs,key=pairs.get)
phase(15, 'Which two reference voltages best resist bounded reading errors?',
      'Of the six reference pairs, −90 and −30 mV give the smallest worst error in the two recovered rates.',
      [(len(pairs)==6 and all(min(D(v))>0 for v in V), 'All four voltage settings support the proposed leak directions. They give six possible pairs.'),
       (best==(-90,-30) and .0882<pairs[best][0]<.0883,
        f'The widest pair limits the maximum rate error to {pairs[best][0]:.4f} fmol/s at ±0.1 per net reading.'),
       (worst==(-50,-30) and .2991<pairs[worst][0]<.2993, f'The −50 and −30 pair allows {pairs[worst][0]:.4f} fmol/s.'),
       (all(near(u,v) for u,v in pairs.values()), 'For every pair the sum of absolute error contributions agrees with the largest of 16 corner errors.')],
      'This ranks six mathematical designs under one linear law with known inputs. A different law or error scale could change the ranking.')

third=restore(V[2],records[2][0],g)
fourth=restore(V[3],records[3][0],g)
phase(16, 'What can the model predict if potassium is hidden at a third voltage?',
      'With sodium observed, the fitted model predicts potassium will flow outward at 14.713 fmol/s in the third synthetic condition.',
      [(near(records[2][0],17.1483996202), 'At −30 mV the net sodium reading supplied to the inverse is 17.1484 fmol/s.'),
       (near(third[0],9.25), 'That reading yields a rate of 9.25 fmol/s before revealing the potassium value.'),
       (near(third[1],records[2][1]) and third[1]<0, 'The predicted negative inward potassium rate matches the hidden record.'),
       (near(fourth[1],records[3][1]) and fourth[1]>0, f'An additional check at −90 mV correctly predicts the reversal to {fourth[1]:.3f} fmol/s inward.')],
      'The same law generated the training and withheld records. The inverse calculation still needs testing on independent measurements.')

# Use equally spaced voltages so a linear combination cancels constant and linear terms.
curve=.03
bent=[signal(v,p,curve) for v,p in zip(V,P)]
gb=fit(*V[:2],*bent[:2])
def residual(data):
    vals=list(map(eliminate,data))
    return vals[0]-2*vals[1]+vals[2]
miss=bent[2][1]-restore(V[2],bent[2][0],gb)[1]
phase(17, 'Can a curved sodium leak escape a two-setting check?',
      'Yes. Adding curvature leaves two exact fits while producing a detectable error at the third voltage.',
      [(near(residual(records),0), 'In the original model the potassium–sodium contrast has zero second difference at the three equally spaced voltages.'),
       (all(near(restore(v,s[0],gb)[1],s[1]) for v,s in zip(V[:2],bent[:2])) and min(gb)>0, 'With the added quadratic leak term, both fitting observations still agree with positive fitted coefficients.'),
       (near(3*miss,residual(bent)) and near(miss,0.148950709), f'The third potassium prediction now misses by {miss:.4f} fmol/s.'),
       (abs(residual(bent))>20*.02, 'At ±0.02 per reading the largest error in the second difference is 0.40, less than the observed discrepancy of 0.447.')],
      'The additional sodium leak is 0.03 times the squared change in its driving energy, in the units specified in the study. Other departures can create the same discrepancy.')

def disguised(z,p):
    i,j=D(z)
    extra=5*i*j/(dn*dk)
    return p+extra,15*i/dn+3*extra,12*j/dk+2*extra


grid=[-92+i for i in range(159)]
rivals=[disguised(z,8) for z in grid]
phase(18, 'Could a nonlinear alternative survive every voltage comparison?',
      'Yes. A hidden circulation proportional to the product of the two driving forces preserves both net fluxes even as voltage changes.',
      [(near(disguised(-70,8)[0],13), 'The alternative raises the reference pump rate from 8 to 13 fmol/s.'),
       (all(min(s)>0 for s in rivals) and all(admissible(z) for z in grid), 'All 159 integer voltages from −92 to 66 mV keep the proposed forward and passive directions.'),
       (near(disguised(high,8)[1],0) and near(disguised(low,8)[2],0), 'Each added leak vanishes when its own driving force reaches zero.'),
       (all(all(near(m,n) for m,n in zip(signal(z,8),flows(*s))) for z,s in zip(grid,rivals)), 'Every net reading matches. Each extra cycle is canceled by three extra sodium and two extra potassium leak units.')],
      'The rival allows each leak to depend on both driving forces and the pump to change with them. An independent leak observation can reject it.')

# A triangular pulse saturates the integral bound for equal sampled endpoints.
def excess(width):
    return Q(width)**2/4
def tent(t,width):
    return min(t,width-t)
def integrate_tent(width):
    times=[width*Q(i,20) for i in range(21)]
    return sum((r-l)*(tent(l,width)+tent(r,width))/2 for l,r in zip(times,times[1:]))


phase(19, 'If the rate is measured only at the ends of six seconds, how much extra ATP use could be missed?',
      'With the same measured rate of 8 at both ends and a slope limit of 1 fmol/s², a hidden burst can cost as much as 450 extra picojoules.',
      [(tent(0,6)==tent(6,6)==0 and tent(3,6)==3, 'The steepest permitted rise and fall meet at 11 fmol/s after three seconds.'),
       (all(flows(*hidden(8+tent(Q(i,10),6)))==(9,4) for i in range(61)), 'Compensating leaks keep both net readings fixed at all 61 sampled points.'),
       (integrate_tent(6)==excess(6)==9 and G*excess(6)==450, 'The area between the triangular burst and the flat rate is 9 fmol of cycles.'),
       (2*excess(3)*G==225, 'Another exact rate of 8 at the midpoint halves the largest possible extra cost to 225 picojoules.')],
      'The slope limit is imposed, and the extra rate readings are independent of the net fluxes. Faster changes would weaken the guarantee.')

def avg_error(k,noise):
    return noise+Q(6,4*k)
def minimum_gaps(noise):
    return next(k for k in range(1,200) if avg_error(k,noise)<=err)
m0,m1=minimum_gaps(0),minimum_gaps(Q(3,100))
phase(20, 'How often must the rate be checked to bound its six-second average?',
      'For readings centered at 8, equal spacing minimizes the worst hidden average under the slope limit. A ±0.1 fmol/s target needs 16 exact readings including both ends.',
      [(excess(1)+excess(5)>2*excess(3), 'Gaps of one and five seconds allow 6.5 fmol above baseline. Two equal gaps allow only 4.5.'),
       (all(excess(j)+excess(k)-2*excess(Q(j+k,2))==Q((j-k)**2,8) for j,k in product(range(1,10),repeat=2)), 'Averaging two gap lengths cuts their combined bound by one eighth of their squared difference. All 81 integer examples agree.'),
       (m0==15 and avg_error(m0,0)==err and avg_error(m0-1,0)>err, 'Fifteen equal gaps just meet the target. Fourteen do not.'),
       (m1==22 and avg_error(21,Q(3,100))>err, 'Allowing ±0.03 fmol/s of meter error raises the minimum to 22 gaps, or 23 readings.')],
      'This is a conditional design calculation for an assumed slope of at most 1 fmol/s². The guaranteed error includes persistent meter bias.')

if len(questions)!=20:
    raise ValueError('Missing question')
(here/'questions.json').write_text(json.dumps(questions,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Verified 20 physical questions and all 80 checks.')

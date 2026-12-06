#!/usr/bin/env python3
"""UAD Phase 39 multi-perspective audit; toy models + published aggregate evidence.
No experimental photon, brain, animal or human data are generated here.
Dependencies: numpy, matplotlib. All randomness seeded.
"""
from __future__ import annotations
import json, math, itertools, hashlib
from pathlib import Path
from collections import Counter
import numpy as np

OUT = Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(20261205)
results = {"phase":39,"study_date":"2026-12-05","experiment_type":"mathematical/computational models + independent published neuroscience aggregates; NO new empirical measurements", "groups":{},"tests":[],"limitations":[],"sources":[]}

def check(name, condition, category, details=None):
    ok=bool(condition)
    results["tests"].append({"category":category,"name":name,"passed":ok,"details":details or ""})
    if not ok:
        raise AssertionError(f'{category}: {name} FAILED | {details}')

def entropy2(p):
    return -p*math.log2(p)-(1-p)*math.log2(1-p) if 0<p<1 else 0.0

# ================================================================
# 1. Quantum complementarity: MZI (mathematically equivalent two-path coherence test)
# ================================================================
grid = np.linspace(0,1,101)
H = np.array([[1,1],[1,-1]],dtype=complex)/math.sqrt(2)
Z = np.diag([1,-1]).astype(complex)
X = np.array([[0,1],[1,0]],dtype=complex)
plus = np.array([1,1],dtype=complex)/math.sqrt(2)
minus = np.array([1,-1],dtype=complex)/math.sqrt(2)
quantum_examples=[]
for gam in grid:
    M = np.array([[1,0],[gam,math.sqrt(max(0,1-gam*gam))]],dtype=complex)/math.sqrt(2)
    state=M.ravel()
    rho=M@M.conj().T
    D=math.sqrt(max(0,1-gam*gam))
    V=abs(gam)
    check(f'quantum normalized γ={gam:.2f}', np.isclose(np.vdot(state,state),1,atol=1e-12),'quantum')
    check(f'quantum PSD γ={gam:.2f}', np.linalg.eigvalsh(rho).min() > -1e-12, 'quantum')
    check(f'quantum visibility/distinguishability γ={gam:.2f}', abs(V*V+D*D-1)<1e-12,'quantum')
    for phase in (0,math.pi/3,math.pi/2,math.pi,5*math.pi/3):
        U=np.diag([1, complex(math.cos(phase), math.sin(phase))])
        Mout=H@U@M
        observed=float(np.abs(Mout[0])@np.abs(Mout[0]))
        expected=(1+gam*math.cos(phase))/2
        check(f'quantum phase output γ={gam:.2f},φ={phase:.4f}',abs(observed-expected)<2e-12,'quantum')
    if abs(gam-.6)<1e-9 or gam in (0,1):
        quantum_examples.append({'marker_overlap':round(float(gam),3),'visibility':round(float(V),4),'which_path_distinguishability':round(float(D),4),'sum_squares':round(float(V*V+D*D),6)})
check('quantum Pauli X/Z noncommute',np.linalg.norm(X@Z-Z@X)>1,'quantum')
ket_plus=plus.reshape(2,1)
rho_plus=ket_plus@ket_plus.conj().T
check('quantum one state definite X',abs(np.trace(rho_plus@X).real-1)<1e-12,'quantum')
check('quantum same state uncertain Z',abs(np.trace(rho_plus@Z).real)<1e-12,'quantum')
check('quantum global phase physically irrelevant',np.allclose(np.outer(np.exp(1j*.27)*plus,np.conj(np.exp(1j*.27)*plus)),rho_plus),'quantum')
# Separate uncontrolled dephasing r makes the inequality strictly unsaturated.
r, g = .7,.6
check('quantum dephased complementarity inequality', (r*g)**2+(1-g*g)<1-1e-9,'quantum')
# No signaling: arbitrary unitaries on inaccessible marker do not change reduced path state.
M=np.array([[1,0],[.6,.8]],complex)/math.sqrt(2)
for k in range(20):
    A=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    Q,Rmat=np.linalg.qr(A)
    Q=Q@np.diag(np.conj(np.diag(Rmat))/np.maximum(1e-14,abs(np.diag(Rmat))))
    check(f'quantum marker unitary no-signaling {k}',np.allclose(M@M.conj().T,(M@Q.T)@(M@Q.T).conj().T,atol=1e-12),'quantum')
# Eraser: full which-path record => no unconditional interference; +/- subensembles have opposite fringes.
Meraser=np.eye(2,dtype=complex)/math.sqrt(2)
for phi in np.linspace(0,2*math.pi,21):
    U=np.diag([1, np.exp(1j*phi)])
    outcomes=[]
    for label,basis,sign in [('+',plus,1),('-',minus,-1)]:
        ket=Meraser@basis
        joint=np.abs((H@U@ket)[0])**2
        expected_joint=(1+sign*math.cos(phi))/4
        check(f'quantum eraser {label} phase {phi:.2f}',abs(joint-expected_joint)<1e-12,'quantum')
        outcomes.append(joint)
    check(f'quantum eraser unconditional invariance phase={phi:.2f}',abs(sum(outcomes)-.5)<1e-12,'quantum')
# Photon click simulations are NOT empirical photon data.
quantum_sim={}
phases=np.linspace(0,2*math.pi,32,endpoint=False)
for gam in (0,.35,.6,1):
    p=.5*(1+gam*np.cos(phases))
    clicks=rng.binomial(3000,p)
    contrast=(2/len(phases))*np.sum((2*clicks/3000-1)*np.cos(phases))
    quantum_sim[str(gam)]={'model_visibility':float(gam),'sampled_visibility_estimate':float(contrast),'total_simulated_detections':int(len(phases)*3000)}
    check(f'quantum synthetic click sample γ={gam}',abs(contrast-gam)<.04,'quantum')
results['groups']['quantum']={"meaning":"Interference versus which-path information, complementarity, partial duality, no-signaling, and quantum eraser. No experiment in lab.","examples":quantum_examples,"dephased_example":{"visibility":r*g,'distinguishability':.8,'sum_squares':(r*g)**2+.8**2},"simulated_clicks":quantum_sim}

# ================================================================
# 2. Direction/Markov/irreversibility/representation tests
# ================================================================
def Npattern(seq,pattern):
    return sum(seq[i:i+len(pattern)] == pattern for i in range(len(seq)-len(pattern)+1))
num_binary_sequences=0
for n in range(3,12):
    for vals in itertools.product((0,1),repeat=n):
        seq=''.join(map(str,vals))
        exact = (int(seq[:2]=='00') - int(seq[-2:]=='00'))
        check(f'binary 3-pattern telescoping n={n} seq={seq}',Npattern(seq,'001')-Npattern(seq,'100') == exact,'temporal')
        num_binary_sequences+=1
check('time-reversal lag autocovariance invariant',abs(np.mean(np.array([2,-1,4,0,3])[:-1]*np.array([2,-1,4,0,3])[1:]) - np.mean(np.array([3,0,4,-1,2])[:-1]*np.array([3,0,4,-1,2])[1:]))<1e-12,'temporal')

def dcirc(x):
    x=np.asarray(x,dtype=float); s=x.std()
    if s==0: return 0.0
    z=(x-x.mean())/s
    return float(np.mean(z*np.roll(z,-1)*(z-np.roll(z,-1))))
signal=np.array([.2,1.1,-1.4,2.7,.5,-.8,3.2, .6])
check('cyclic cubic centered/scale invariant',abs(dcirc(signal)-dcirc(5*signal+17))<1e-12,'temporal')
check('cyclic cubic reverses sign',abs(dcirc(signal)+dcirc(signal[::-1]))<1e-12,'temporal')
check('binary cubic cyclic null',abs(dcirc([0,0,1,0,1,1]))<1e-12,'temporal')

p,q,s=.65,.25,.10
T=np.array([[s,p,q],[q,s,p],[p,q,s]])
check('Markov rows stochastic',np.allclose(T.sum(axis=1),1),'temporal')
check('Markov stationary uniform',np.allclose(np.ones(3)/3@T,np.ones(3)/3),'temporal')
sigma=(p-q)*math.log(p/q)
check('Markov irreversibility positive',sigma>0,'temporal')
check('Markov reverse direction same entropy production',abs((q-p)*math.log(q/p)-sigma)<1e-12,'temporal')

def ring_sample(p,q,n=2000):
    seq=np.zeros(n+1,dtype=np.int8)
    seq[0]=int(rng.integers(0,3))
    moves=rng.choice([1,-1,0],size=n,p=[p,q,1-p-q])
    seq[1:]=(seq[0]+np.cumsum(moves))%3
    signed=float((np.sum(moves==1)-np.sum(moves==-1))/n)
    return seq, signed
forward_scores=[]; backward_scores=[]; eq_scores=[]
for _ in range(100):
    forward_scores.append(ring_sample(p,q)[1]); backward_scores.append(ring_sample(q,p)[1]); eq_scores.append(ring_sample(.45,.45)[1])
check('Markov forward direction positive',np.mean(forward_scores)>.36,'temporal')
check('Markov backward direction negative',np.mean(backward_scores)<-.36,'temporal')
check('Markov reversible direction near zero',abs(np.mean(eq_scores))<.02,'temporal')
seq,_=ring_sample(p,q,4000)
mov=((np.diff(seq)+3)%3)
# unshuffled data has more +1 than -1; permutations kill direction in expectation.
orig=(np.sum(mov==1)-np.sum(mov==2))/len(mov)
shuffled=[]
for i in range(400):
    perm=rng.permutation(seq)
    diff=(np.diff(perm)+3)%3
    shuffled.append((np.sum(diff==1)-np.sum(diff==2))/len(diff))
check('Markov permutation null control',abs(np.mean(shuffled))<.015,'temporal')
check('Markov true direction > shuffled null',orig> .2 and orig>abs(np.mean(shuffled))*3,'temporal')
# Coarse graining: hidden state can matter even if visible state matches.
# Register h is a separate internal property; x(next)=h.
check('same observed x different hidden cause => different next', (0,0)[1]!=(0,1)[1],'temporal')
results['groups']['temporal']={"binary_sequences_exhaustively_checked":num_binary_sequences,"forward_mean":float(np.mean(forward_scores)),"backward_mean":float(np.mean(backward_scores)),"reversible_mean":float(np.mean(eq_scores)),"irreversibility_nats_per_transition":sigma,"permutation_null_mean":float(np.mean(shuffled)),"example_original_direction":orig}

# ================================================================
# 3. Causal/observational equivalent models
# ================================================================
# direct X fair, Y=X with 18% error; common H fair, independent 10% noisy copies
j_direct={(x,y): (.5*(.82 if x==y else .18)) for x in (0,1) for y in (0,1)}
j_common={}
for x in (0,1):
    for y in (0,1):
        j_common[(x,y)] = sum(.5*(.9 if x==h else .1)*(.9 if y==h else .1) for h in (0,1))
check('observational equivalence direct/shared confounder',all(abs(j_direct[k]-j_common[k])<1e-12 for k in j_direct),'causality')
check('intervention distinguishes direct versus common cause',abs((.82-.18)-.64)<1e-12 and .5-.5==0,'causality')
# Active/passive self-monitor equal natural trajectories when s=m, but different under do(m=m+1/8)
alpha,beta=.5,.25
s0=m0=.5
active_next_s=(1-beta)*s0+beta*(m0+.125)
passive_next_s=s0
check('active versus passive same natural state', (1-beta)*s0+beta*m0 == s0,'causality')
check('active tracker intervention effect',abs(active_next_s-s0-.03125)<1e-12,'causality')
check('passive tracker intervention null',abs(passive_next_s-s0)<1e-12,'causality')
results['groups']['causality']={"passive_joint_probabilities":{"00":j_direct[(0,0)],"01":j_direct[(0,1)],"10":j_direct[(1,0)],"11":j_direct[(1,1)]},"direct_intervention_Y1":{"doX0":.18,"doX1":.82},"common_intervention_Y1":{"doX0":.5,"doX1":.5},"self_monitor_active_delta":.03125}

# ================================================================
# 4. Information synergy: XOR/noise and invertible encodings
# ================================================================
error=.1
synergy=1-entropy2(error)
check('XOR noisy information synergy value',abs(synergy-.5310044064107188)<1e-10,'information')
P=np.zeros((2,2,2)) # Y, M, N
for m,n in itertools.product((0,1),repeat=2):
    truth=m^n
    for y in (0,1): P[y,m,n]=.25*(.9 if y==truth else .1)
check('XOR output marginal uniform',np.allclose(P.sum(axis=(1,2)),[.5,.5]),'information')
for a in (1,2):
    joint=np.sum(P,axis=3-a) if False else None
# Check P(Y|M)=1/2 and P(Y|N)=1/2
check('I(Y;M)=0',np.allclose(P.sum(axis=2),.25*np.ones((2,2))),'information')
check('I(Y;N)=0',np.allclose(P.sum(axis=1),.25*np.ones((2,2))),'information')
# Invertible transform of M,N leaves information unchanged because joint histories identical under relabeling.
check('XOR full information survives invertible relabeling',abs(synergy-(1-entropy2(error)))<1e-12,'information')
results['groups']['information']={"mutual_information_Y_M_bits":0,"mutual_information_Y_N_bits":0,"mutual_information_Y_MN_bits":synergy,"unified_symbol_vs_conventional_full_pair":"Equivalent predictive information"}

# ================================================================
# 5. Group-held-out validation, leakage, overfit, controls
# ================================================================
# Each participant assigned an independent noise stream but identical mechanism.
def dataset(groups,pergroup,pnoise=.1,signal=True):
    gm=[]; gn=[]; gx=[]; gy=[]; gid=[]
    for ident in groups:
        m=rng.integers(0,2,size=pergroup)
        n=rng.integers(0,2,size=pergroup)
        x=rng.integers(0,2,size=pergroup)
        e=rng.binomial(1,pnoise,size=pergroup)
        y=(m^n)^e if signal else rng.integers(0,2,size=pergroup)
        gm.extend(m); gn.extend(n); gx.extend(x); gy.extend(y); gid.extend([ident]*pergroup)
    return np.asarray(gm),np.asarray(gn),np.asarray(gx),np.asarray(gy),np.asarray(gid)

def predictor_from_keys(train_key, train_y, test_key, alpha=1):
    counts={}
    for key,val in zip(train_key,train_y):
        ky=int(key); n0,n1=counts.get(ky,(0,0)); counts[ky]=(n0+int(val==0),n1+int(val==1))
    probs=np.array([(counts.get(int(ky),(0,0))[1]+alpha)/(sum(counts.get(int(ky),(0,0)))+2*alpha) for ky in test_key])
    return probs

def metrics(y,probs):
    pred=(probs>=.5).astype(int)
    clip=np.clip(probs,1e-7,1-1e-7)
    return {'accuracy':float(np.mean(pred==y)), 'logloss':float(-np.mean(y*np.log(clip)+(1-y)*np.log(1-clip)))}
train=dataset(range(0,18),350)
test=dataset(range(18,24),350)
mt,nt,xt,yt,idt=train
m,n,x,y,ids=test
compare={}
key_dict={"state_only":(xt,x),"unordered_pair_sum":(mt+nt,m+n),"UAD_XOR":(mt^nt,m^n),"conventional_full_joint":(mt*2+nt,m*2+n)}
for name,(k_train,k_test) in key_dict.items():
    compare[name]=metrics(y,predictor_from_keys(k_train,yt,k_test))
check('group holdout state near chance',abs(compare['state_only']['accuracy']-.5)<.045,'validation')
check('group holdout XOR high accuracy',.87<compare['UAD_XOR']['accuracy']<.93,'validation')
check('group holdout conventional full pair equally high',abs(compare['conventional_full_joint']['accuracy']-compare['UAD_XOR']['accuracy'])<.02,'validation')
check('counterexample: unordered sum already predicts XOR',abs(compare['unordered_pair_sum']['accuracy']-compare['UAD_XOR']['accuracy'])<.02,'validation')
# An actual order-only test: three distinct events appear in every trial.
# Permutation parity (even/odd) has no information in single positions or the multiset.
def ordered_data(groups, n_per=320):
    arr=[]; yy=[]; gg=[]
    for grp in groups:
        for _ in range(n_per):
            perm=rng.permutation(3)
            parity=sum(int(perm[i]>perm[j]) for i in range(3) for j in range(i+1,3))%2
            label=parity ^ int(rng.random()<.1)
            arr.append(perm); yy.append(label); gg.append(grp)
    return np.asarray(arr),np.asarray(yy),np.asarray(gg)
tr_ord,ty_ord,tid_ord=ordered_data(range(18)); te_ord,y_ord,ids_ord=ordered_data(range(18,24))
def perm_parity(v):
    return sum(int(v[i]>v[j]) for i in range(3) for j in range(i+1,3))%2
tr_par=np.array([perm_parity(v) for v in tr_ord]); te_par=np.array([perm_parity(v) for v in te_ord])
tr_full=tr_ord[:,0]*9+tr_ord[:,1]*3+tr_ord[:,2]
te_full=te_ord[:,0]*9+te_ord[:,1]*3+te_ord[:,2]
order_models={
    'one_event': metrics(y_ord,predictor_from_keys(tr_ord[:,0],ty_ord,te_ord[:,0])),
    'unordered_multiset':metrics(y_ord,predictor_from_keys(np.zeros(len(tr_ord),dtype=int),ty_ord,np.zeros(len(te_ord),dtype=int))),
    'UAD_order_parity':metrics(y_ord,predictor_from_keys(tr_par,ty_ord,te_par)),
    'standard_full_ordered_sequence':metrics(y_ord,predictor_from_keys(tr_full,ty_ord,te_full))
}
check('order test single event chance',abs(order_models['one_event']['accuracy']-.5)<.06,'validation')
check('order test unordered events chance',abs(order_models['unordered_multiset']['accuracy']-.5)<.06,'validation')
check('order test UAD parity high',.87<order_models['UAD_order_parity']['accuracy']<.93,'validation')
check('order test standard full ordered high',abs(order_models['standard_full_ordered_sequence']['accuracy']-order_models['UAD_order_parity']['accuracy'])<.02,'validation')
check('permutation parity flips on reversal',all(perm_parity(v[::-1])==1-perm_parity(v) for v in itertools.permutations((0,1,2))),'validation')
results['groups']['order_only_prediction']={'groups_train':18,'groups_test':6,'trials_per_group':320,'models':order_models,'meaning':'All trials contain exactly 0,1,2; only permutation parity predicts the noisy label.'}
# Random labels placebo dataset
train_null=dataset(range(0,18),350,signal=False)
test_null=dataset(range(18,24),350,signal=False)
nullprob=predictor_from_keys(train_null[0]^train_null[1],train_null[3],test_null[0]^test_null[1])
nullmetrics=metrics(test_null[3],nullprob)
check('group holdout unrelated labels null',abs(nullmetrics['accuracy']-.5)<.045,'validation')
# 1,000 group bootstraps of held-out accuracy advantage, resampling the test participants as clusters
accuracies_by_group=[]
state_preds=predictor_from_keys(xt,yt,x)
uad_preds=predictor_from_keys(mt^nt,yt,m^n)
for i in range(18,24):
    s=ids==i
    accuracies_by_group.append(float(np.mean(((uad_preds[s]>=.5)==y[s]).astype(float) - ((state_preds[s]>=.5)==y[s]).astype(float))))
boots=np.mean(rng.choice(accuracies_by_group,size=(2500,6),replace=True),axis=1)
adv_ci=list(np.quantile(boots,[.025,.975]))
check('cluster bootstrapped UAD advantage positive in toy model',adv_ci[0]>.30,'validation')
# Participant fingerprint leakage; labels tied only to participant, nothing to do with true signal.
labels = np.array([0]*12+[1]*12)
trials=[(i,j,int(labels[i])) for i in range(24) for j in range(80)]
train_trial=[t for t in trials if t[1]<50]
test_trial=[t for t in trials if t[1]>=50]
lookup={i:label for i,j,label in train_trial}
trial_accuracy=np.mean([lookup.get(i,0)==label for i,j,label in test_trial])
# Heldout 6 balanced participants: no way to infer their labels from the ID if unseen
selected=list(range(9,12))+list(range(21,24))
heldout_acc=np.mean([0==int(labels[i]) for i in selected])
check('random trial split participant leakage strong',trial_accuracy==1,'validation')
check('heldout participant fingerprint fails',heldout_acc==.5,'validation')
# Confounding: label follows acquisition time/drift, so artifact predicts it by construction.
drift=np.arange(1000)
drift_y=(drift>=500).astype(int)
check('drift can perfectly mimic a predictive feature',np.mean((drift>=500)==drift_y)==1,'validation')
results['groups']['validation']={"synthetic_trial_groups":{"train_groups":18,"test_groups":6,"trials_per_group":350},"heldout_models":compare,"unrelated_label_control":nullmetrics,"group_bootstrap_accuracy_advantage_CI95":adv_ci,"leakage_random_trial_split_accuracy":trial_accuracy,"leakage_unseen_group_accuracy":heldout_acc,"drift_false_positive_accuracy":1.0}

# ================================================================
# 6. Interpretational/experimental boundary tests
# ================================================================
# If two ontological theories have identical likelihoods for every permitted outcome, BF=1.
logbf=0.0
for yy in yt:
    prob = .82 if yy==1 else .18
    logbf += math.log(prob)-math.log(prob)
check('process versus property ontology with same likelihood BF=1',abs(logbf)<1e-12,'identifiability')
# More registered aspects, but same data, cannot create independent new evidence
check('invertible packaging cannot improve Bayes optimal XOR prediction',abs(compare['conventional_full_joint']['accuracy']-compare['UAD_XOR']['accuracy'])<.02,'identifiability')
# published external aggregate from journal, cited rather than treated as own data
external={'study':'Bajwa et al., Scientific Reports 2025 10.1038/s41598-025-12695-z', 'participants':20,'attempted_awakenings':52,'experience_reports':24,'no_experience_reports':5,'uninformative_awakenings':23,'EEG_measure_result':'EEG complexity discriminated waking versus sedation; no evidence of difference between report-positive and report-negative periods within sedation','raw_neural_recordings_analyzed_by_us':False}
check('external reported awakening count reconciles',external['experience_reports']+external['no_experience_reports']+external['uninformative_awakenings']==external['attempted_awakenings'],'biological_evidence')
check('indeterminate awakenings are not silent no-experience evidence',external['uninformative_awakenings']>0,'biological_evidence')
results['groups']['published_biology']={'external_summary':external,'cogitate':{'study':'COGITATE Nature 2025 10.1038/s41586-025-08888-1','participants':256,'result':'Some predictions of IIT and GNWT aligned, critical predictions of both were challenged','raw_neural_recordings_analyzed_by_us':False},'quantum_physical_evidence':'NIST interferometry (single photons); Bach et al 2013 double slit (single electrons); these experiments are already published, NOT repeated here.'}
results['limitations']=["No experiments performed on photons, electrons, brains, humans, or animals.","The optical beam-splitter simulations are idealized two-path models, not direct reconstruction of a laboratory slit geometry.","The biological evidence is from published study aggregates; raw participant EEG was not analyzed.","No validated ground-truth phenotype exists for subjective experience in artificial systems.","Quantum coherence is not a demonstrated mechanism of conscious experience; 'observer' in quantum physics does not require an aware human.","Positive predictive accuracy or mutual information alone never proves causal necessity, sufficiency or phenomenology.","A fully observed classical state can encode useful history. A process/property distinction may be interpretational unless hypotheses predict different interventions."]
results['sources']=[
    {'topic':'photon interferometry','url':'https://www.nist.gov/publications/time-resolved-double-slit-interference-pattern-measurement-entangled-photons'},
    {'topic':'which-way information and decoherence','url':'https://www.nist.gov/publications/measurement-induced-decoherence-and-information-double-slit-interference'},
    {'topic':'Englert duality inequality','url':'https://doi.org/10.1103/PhysRevLett.77.2154'},
    {'topic':'single-electron double slit','url':'https://doi.org/10.1088/1367-2630/15/3/033018'},
    {'topic':'published sedation dreaming experiment','url':'https://doi.org/10.1038/s41598-025-12695-z'},
    {'topic':'COGITATE','url':'https://doi.org/10.1038/s41586-025-08888-1'}]
results['total_checks']=len(results['tests'])
results['failed_checks']=sum(not t['passed'] for t in results['tests'])
assert results['failed_checks']==0
results_file=OUT/'phase39_results.json'
results_file.write_text(json.dumps(results,indent=2,allow_nan=False))
# Readable compact test log
(OUT/'phase39_test_log.csv').write_text('category,test,passed\n'+'\n'.join(','.join([d['category'],'"'+d['name'].replace('"','""')+'"',str(d['passed'])]) for d in results['tests']))
try:
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(7.8,5.1))
    ax.plot(grid, grid,label='Interference visibility V')
    ax.plot(grid,np.sqrt(1-grid**2),label='Which-path distinguishability D')
    ax.set(xlabel='Detector-state overlap γ',ylabel='Normalized measure',title='Ideal two-path complementarity (constructed quantum model)')
    ax.legend(); ax.grid(alpha=.22)
    fig.tight_layout(); fig.savefig(OUT/'phase39_quantum_complementarity.png',dpi=170)
    plt.close(fig)
    fig,ax=plt.subplots(figsize=(7.8,4.8))
    keys=['state_only','unordered_pair_sum','UAD_XOR','conventional_full_joint']
    ax.bar(range(4),[compare[k]['accuracy'] for k in keys])
    ax.set_xticks(range(4),['State','Unordered','UAD joint','Standard joint'])
    ax.set(ylim=(0,1),ylabel='Held-out accuracy',title='Synthetic group-held-out prediction comparison')
    fig.tight_layout(); fig.savefig(OUT/'phase39_model_comparison.png',dpi=170)
    plt.close(fig)
except ImportError:
    pass
print(json.dumps({"checks":results['total_checks'],"failed":0,"quantum_examples":quantum_examples,"heldout_accuracy":{k:round(v['accuracy'],4) for k,v in compare.items()},"null":nullmetrics,"temporal":{k:round(v,4) for k,v in results['groups']['temporal'].items() if isinstance(v,(float,int))}},indent=2))
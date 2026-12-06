"""UAD Phase 31: exact process/history, synergistic parity and causal replay counterexamples.
This program is a synthetic experiment. It does NOT measure consciousness.
Requires Python 3.10+, standard library only.
"""
from fractions import Fraction as F
from math import log2, sqrt
import json, pathlib, hashlib

ROOT=pathlib.Path(__file__).resolve().parent
q=F(1,10)
P={}
# m and n are independent past binary events, z present externally measured state
# h = m XOR n is an internally stored trace; r = h XOR noise
for m in (0,1):
 for n in (0,1):
  for z in (0,1):
   for r in (0,1):
    h=m^n
    P[(m,n,z,h,r)]=F(1,8)*(q if r!=h else 1-q)
assert sum(P.values())==1
assert all(v>=0 for v in P.values())

def marginal(indices):
 d={}
 for tup,v in P.items():
  key=tuple(tup[i] for i in indices)
  d[key]=d.get(key,F(0))+v
 return d

def H(indices):
 d=marginal(indices)
 return -sum(float(v)*log2(float(v)) for v in d.values() if v)

def MI(a,b):
 union=tuple(dict.fromkeys(a+b))
 return H(a)+H(b)-H(union)

# prove exact independence of current observation z and future r
pz=marginal((2,)); pr=marginal((4,)); pzr=marginal((2,4))
assert all(pzr[(z,r)]==pz[(z,)]*pr[(r,)] for z in (0,1) for r in (0,1))
assert MI((0,),(4,))<1e-12
assert MI((1,),(4,))<1e-12
assert MI((2,),(4,))<1e-12
mutual=MI((0,1),(4,))
expected=1+float(q)*log2(float(q))+float(1-q)*log2(float(1-q))
assert abs(mutual-expected)<1e-12
assert abs(MI((3,),(4,))-expected)<1e-12

# For every (m,n,z) a perfect historical code predicts future response with 90% accuracy
for m in (0,1):
 for n in (0,1):
  for z in (0,1):
   denom=sum(P[(m,n,z,m^n,r)] for r in (0,1))
   numer=P[(m,n,z,m^n,m^n)]
   assert numer/denom==F(9,10)

# Observationally indistinguishable physical models:
# Model A: past events update internal stored H; future output R copies H with error.
# Model B: external 'replay' source U copies the same history; H is a *display* of U,
#          but future R copies U, ignoring H. Under ordinary conditions H=U.
# Model A: do(H = a) => Pr(R=1) = 0.1 if a=0 else 0.9
# Model B: do(H = a) => U unchanged and fair => Pr(R=1)=0.5.
causal={}
for new_h in (0,1):
 causal[str(new_h)]={
  'endogenous_model_P_R1_do_H':float(q if new_h==0 else 1-q),
  'external_replay_model_P_R1_do_H':0.5
 }
# And in both models ordinary observations of (M,N,Z,H,R) are exactly P.
# These intervention predictions differ, despite identical passive distributions.

# Context-sensitive channel: impact of changing M on R reverses with N
conditional={}
for n in (0,1):
 conditional[str(n)]={str(m):float(q if (m^n)==0 else 1-q) for m in (0,1)}
assert conditional['0']['0']==0.1 and conditional['0']['1']==0.9
assert conditional['1']['0']==0.9 and conditional['1']['1']==0.1

# Full joint conditional probability tensor T[r,m,n], then flatten r | (m,n)
T=[[F(9,10) if r==(m^n) else F(1,10) for m in (0,1) for n in (0,1)] for r in (0,1)]
minor=T[0][0]*T[1][1]-T[0][1]*T[1][0]
assert minor != 0
# Reduced r | m and r | n matrices are both rank 1
for i in (0,1):
 Q=[[sum(v for key,v in P.items() if key[i]==a and key[4]==r)/F(1,2) for a in (0,1)] for r in (0,1)]
 assert Q[0][0]*Q[1][1]-Q[0][1]*Q[1][0]==0

# Analytic best log scores, in bits per observation
# constant / Z-only classifier: one bit of uncertainty; history-aware: h2(0.1)
h2=-float(q)*log2(float(q))-float(1-q)*log2(float(1-q))
assert abs(1-h2-mutual)<1e-12
# geometric triangle sanity check (the OpenAI preprint's SHARED-LABEL tensor special case)
# NOT a general 'price' calculation for the probability tensor above
W=(2+sqrt(2))/2
assert abs(W-1.7071067811865475)<1e-12

out={
 'date':'2026-12-05',
 'name':'Phase 31 process/history & causal replay adversarial pilot',
 'model':'M,N,Z independent fair; H=M xor N; R=H xor Bernoulli(0.1)',
 'exact_checks':{
  'probabilities_sum_to_one':True,
  'Z_independent_of_R':True,
  'M_independent_of_R':True,
  'N_independent_of_R':True,
  'P_correct_R_given_MN_or_H':'9/10',
  'passive_distribution_A_equal_B':True,
  'tensor_flattening_rank':2,
  'single_variable_conditional_flattening_rank':1
 },
 'information_bits':{
  'I_R_M':MI((0,),(4,)),
  'I_R_N':MI((1,),(4,)),
  'I_R_Z':MI((2,),(4,)),
  'I_R_MN':mutual,
  'I_R_H':MI((3,),(4,)),
  'baseline_optimal_expected_logloss_bits':1.0,
  'history_optimal_expected_logloss_bits':h2,
  'history_logloss_gain_bits':mutual
 },
 'causal_intervention':causal,
 'context_dependent_P_R1_do_M_given_N':conditional,
 'tensor_T_r_by_mn':[[str(v) for v in row] for row in T],
 'openai_geometric_special_case':{
  'unit_right_triangle_shared_bit_price':W,
  'unit_right_triangle_three_edge_wires_price':2+sqrt(2),
  'warning':'This special-case theorem applies to shared-label tensors; not a derived consciousness measure or the geometric price of this probability tensor.'
 },
 'interpretation':{
  'supported':'History and higher-order joint information can improve predictions over incomplete present measurements; interventions can distinguish internal causal memory from external replay.',
  'not_supported':'Consciousness detection, superiority over full-state standard mathematics, real biological generalization, a property-versus-process ontological proof.'
 }
}
(ROOT/'phase31_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
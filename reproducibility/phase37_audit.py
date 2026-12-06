"""Phase 37: exact causal identifiability and process/property challenge.
Pure Python 3.10+. All probabilities fractions; no neuroscience dataset is used.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

OUT=Path(__file__).resolve().parent
q=F(1,10)
# A: report-node R is an exogenous fair bit, Y copies it with error 0.18
# B: latent H is fair, R and Y are independently corrupted copies (0.1 error each)
err=2*q*(1-q)
assert err==F(9,50)
obs_A={(r,y):F(1,2)*(1-err if r==y else err) for r,y in product((0,1), repeat=2)}
obs_B={}
for r,y in product((0,1), repeat=2):
    obs_B[r,y]=sum((F(1,2)*(1-q if r==h else q)*(1-q if y==h else q) for h in (0,1)),F(0))
assert obs_A==obs_B
assert sum(obs_A.values())==1
# Intervention on physical node R not merely a question about reporting.
interventions={
    "direct_R_to_Y": {str(r):float(1-err if r==1 else err) for r in (0,1)},
    "latent_common_cause": {str(r):0.5 for r in (0,1)}
}
assert interventions['direct_R_to_Y']['0']==float(err)
assert interventions['direct_R_to_Y']['1']==float(1-err)
# For any finite passive data sequence, likelihood ratio is 1: product distributions match.
for sample in product(list(obs_A),repeat=3):
    lik_A=lik_B=F(1)
    for pair in sample:
        lik_A*=obs_A[pair]; lik_B*=obs_B[pair]
    assert lik_A==lik_B
# Process and property descriptions can be provably equivalent when property is defined from process.
# Process: P is a one-step observed event. Property Phi(P) = 1 iff P=1.
# Observing any function of the same P/Phi pair cannot distinguish 'process-constitutes-property'
# from 'property-labels-process' absent different physical predictions.
for p in (0,1):
    phi=int(p==1)
    assert phi==p
# General inequality for information processing: adding a deterministic derived feature cannot
# recover the information omitted by observation; exact binary example.
# H fair, visible X fixed zero. Both histories have same visible state, distinct responses.
retained_probe={"hidden_0":float(q), "hidden_1":float(1-q)}
assert retained_probe['hidden_1']-retained_probe['hidden_0']==0.8
results={
    "status":"Exact toy-model mathematics; not human or AI consciousness measurements",
    "observation_distribution":{"%d%d"%(r,y):{"fraction":str(obs_A[r,y]),"probability":float(obs_A[r,y])} for r,y in obs_A},
    "intervention_probability_Y1_given_do_R":interventions,
    "passive_bayes_factor_A_over_B":1.0,
    "passive_likelihood_equal_for_all_finite_sequences":True,
    "direct_model_intervention_effect":float((1-err)-err),
    "confounded_model_intervention_effect":0.,
    "process_property_translation": "Phi(P)=P is a definitional identity, not an empirically distinct mechanism",
    "heldout_neuroscience_analysis_performed":False,
    "consciousness_established":False
}
(OUT/'phase37_results.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
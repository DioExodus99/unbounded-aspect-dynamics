#!/usr/bin/env python3
"""Exact and Monte Carlo negative/positive controls for time-direction signatures.
Models are synthetic Markov chains; NO conscious-state conclusions.
"""
import json, math
from fractions import Fraction
from pathlib import Path
import numpy as np

OUT=Path(__file__).parent

def transition(p,q):
    r=1-p-q
    return np.array([[r,p,q],[q,r,p],[p,q,r]],dtype=float)

def analytic_epr(p,q):
    if p<=0 or q<=0: return float('inf')
    return (p-q)*math.log(p/q)

def exact_checks():
    p,q=Fraction(3,5),Fraction(1,5)
    P=[[1-p-q,p,q],[q,1-p-q,p],[p,q,1-p-q]]
    pi=Fraction(1,3)
    assert all(sum(row)==1 for row in P)
    assert all(sum(P[i][j]*pi for i in range(3))==pi for j in range(3))
    assert (p-q)==Fraction(2,5)
    assert all(P[i][(i+1)%3]==p for i in range(3))
    assert all(P[i][(i-1)%3]==q for i in range(3))
    return True

def simulate(P,n,seed):
    rng=np.random.default_rng(seed)
    x=np.empty(n+1,dtype=int);x[0]=int(rng.integers(0,3))
    cum=np.cumsum(P,axis=1)
    u=rng.random(n)
    for t in range(n): x[t+1]=int(np.searchsorted(cum[x[t]],u[t]))
    return x

def counts(x):
    a=x[:-1]; b=x[1:]
    F=int(np.sum((b-a)%3==1)); B=int(np.sum((a-b)%3==1));S=len(a)-F-B
    return F,B,S

def signature(x):
    f,b,s=counts(x);n=f+b+s
    # bounded direction contrast rather than estimate of metaphysical property
    return (f-b)/n

def main():
    exact_checks()
    length=6000; reps=40
    conditions={
        'forward_nonequilibrium':(0.6,0.2),
        'reverse_nonequilibrium':(0.2,0.6),
        'reversible_control':(0.4,0.4)
    }
    data={}
    for ci,(name,(p,q)) in enumerate(conditions.items()):
        P=transition(p,q)
        scores=[]; shuffles=[]; reverse=[]; full_counts=[]
        for i in range(reps):
            x=simulate(P,length,20261205+1000*ci+i)
            s=signature(x)
            scores.append(s); reverse.append(signature(x[::-1]))
            assert abs(s+reverse[-1])<1e-12
            full_counts.append(counts(x))
            z=np.random.default_rng(445566+1000*ci+i).permutation(x)
            shuffles.append(signature(z))
        data[name]={
            'p_forward':p,'p_backward':q,'expected_direction':p-q,
            'analytic_entropy_production_nats_step':analytic_epr(p,q),
            'mean_empirical_direction':float(np.mean(scores)),
            'sd_empirical_direction':float(np.std(scores,ddof=1)),
            'mean_shuffled_direction':float(np.mean(shuffles)),
            'sd_shuffled_direction':float(np.std(shuffles,ddof=1)),
            'max_reversal_error':float(max(abs(a+b) for a,b in zip(scores,reverse))),
            'trials':reps,'transitions_per_trial':length,
            'mean_forward_transitions':float(np.mean([c[0] for c in full_counts])),
            'mean_backward_transitions':float(np.mean([c[1] for c in full_counts])),
        }
    # a counterexample to the notion that any observed direction proves local causal recurrence
    # A precomputed tape can replay any sequence without using the immediately previous displayed symbol.
    tape=[0,1,2,0,1,2]; public=[0,1,2,0,1,2]
    assert tape==public
    # overwriting displayed state at step 1: autonomous oscillator changes phase, read-only tape unaffected
    autonomous_next_after_overwrite=(0+1)%3
    taped_next_after_overwrite=tape[2]
    assert autonomous_next_after_overwrite!=taped_next_after_overwrite
    output={'status':'Synthetic mathematics only; no human EEG or consciousness data',
            'date':'2026-12-05','model':'three-state circulant Markov chain',
            'n_repetitions':reps,'length_transitions':length,'conditions':data,
            'counterexamples':{
                'reversible_process_can_have_rich_dynamics':True,
                'irreversible_dynamics_are_not_a_consciousness_test':True,
                'external_replay_identical_passive_outputs':True,
                'external_replay_differs_under_register_intervention':True,
                'molecular_variables_present':False,
                'experiential_labels_present':False},
            'interpretation':'Time arrow can distinguish specified physical processes, not phenomenal consciousness.'}
    (OUT/'phase38_results.json').write_text(json.dumps(output,indent=2))
    print(json.dumps(output,indent=2))
if __name__=='__main__': main()
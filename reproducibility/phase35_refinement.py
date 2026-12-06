#!/usr/bin/env python3
"""Phase 35: exact binary motif tests and continuous directional diagnostic.
Synthetic mathematical constructions only; not an empirical consciousness test.
"""
import json
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np

OUT=Path(__file__).resolve().parent

def count_linear(bits, motif):
    return sum(tuple(bits[i:i+len(motif)]) == tuple(motif) for i in range(len(bits)-len(motif)+1))

def count_cyclic(bits, motif):
    n=len(bits)
    return sum(tuple(bits[(i+j)%n] for j in range(len(motif))) == tuple(motif) for i in range(n))

def three_boundary_identity(bits):
    n001=count_linear(bits,(0,0,1))
    n100=count_linear(bits,(1,0,0))
    boundary=int(tuple(bits[:2]) == (0,0))-int(tuple(bits[-2:]) == (0,0))
    return n001-n100, boundary

def direction_vector_cyclic(bits, k=4):
    """Use all reversal-asymmetric block pairs, not a post-hoc selected motif."""
    n=len(bits)
    seen=set()
    rows=[]
    for motif in product((0,1), repeat=k):
        if motif==motif[::-1] or motif in seen:continue
        rev=motif[::-1];seen.add(motif);seen.add(rev)
        rows.append((''.join(map(str,motif)),(count_cyclic(bits,motif)-count_cyclic(bits,rev))/n))
    return dict(rows)

def js4_cyclic(bits):
    """Jensen-Shannon divergence of k=4 circular block distribution vs its reversal, bits."""
    n=len(bits);k=4
    p=np.array([count_cyclic(bits,m)/n for m in product((0,1),repeat=k)])
    q=np.array([count_cyclic(bits,m[::-1])/n for m in product((0,1),repeat=k)])
    avg=(p+q)/2
    def kl(a,b):
        mask=a>0
        return float(np.sum(a[mask]*np.log2(a[mask]/b[mask])))
    return (kl(p,avg)+kl(q,avg))/2

def d_standardized(x):
    x=np.asarray(x,dtype=float)
    sd=float(np.std(x))
    if not np.isfinite(sd) or sd==0:return 0.0
    z=(x-float(np.mean(x)))/sd
    return float(np.mean(z*np.roll(z,-1)*(z-np.roll(z,-1))))

def run():
    rng=np.random.default_rng(35005)
    # Exhaustively check algebraic identity on ALL binary strings of lengths 3 through 12.
    cases=0
    for n in range(3,13):
        for b in product((0,1),repeat=n):
            assert three_boundary_identity(b)[0]==three_boundary_identity(b)[1]
            # Every cyclic binary triple has matching reverse counts
            assert count_cyclic(b,(0,0,1))==count_cyclic(b,(1,0,0))
            assert count_cyclic(b,(0,1,1))==count_cyclic(b,(1,1,0))
            cases+=1
    # 001011 periodic cycle proves that 4-bit patterns can detect cyclic direction
    cycle=(0,0,1,0,1,1)
    rev=cycle[::-1]
    v=direction_vector_cyclic(cycle)
    vr=direction_vector_cyclic(rev)
    assert any(abs(a)>0 for a in v.values())
    assert all(np.isclose(v[k],-vr[k]) for k in v)
    assert abs(js4_cyclic(cycle)-js4_cyclic(rev))<1e-12
    # A high resolution null benchmark: iid fair bits (binary sequence with no temporal direction)
    null_js=[];null_v=[]
    for i in range(1000):
        s=rng.integers(0,2,size=240).tolist()
        null_js.append(js4_cyclic(s))
        null_v.append(max(abs(t) for t in direction_vector_cyclic(s).values()))
    # Continuous sign change, translation and positive scale invariance
    x=np.array([-.7,2.4,.1,3.7,-1.3,.6])
    assert abs(d_standardized(x)+d_standardized(x[::-1]))<1e-12
    assert abs(d_standardized(x)-d_standardized(x+5))<1e-12
    assert abs(d_standardized(x)-d_standardized(2*x))<1e-12
    binary=np.array([0,1,0,1,1,0,0,1],dtype=float)
    assert abs(d_standardized(binary))<1e-12
    # Even normalization doesn't eliminate a time-direction false positive due to recording drift
    ramp=np.linspace(0,2,30)
    res={
      'metadata':{'phase':35,'data':'synthetic mathematical examples only','human_data_analyzed':False},
      'three_gram_boundary':{'exhaustive_binary_strings':cases,'identity_holds':True,
       'cyclic_reverse_pairs_zero':True,'phase34_sample_reinterpretation':'001-100 difference is an endpoint term, not evidence of sustained stationary direction'},
      'four_gram_test':{'cycle_bits':''.join(map(str,cycle)),'reversed_bits':''.join(map(str,rev)),
       'vector':v,'reversed_vector':vr,'js4_bits':js4_cyclic(cycle),
       'reversed_js4_bits':js4_cyclic(rev),'reverse_sign_exact':True},
      'iid_null':{'n_samples':1000,'sample_length':240,'js4_mean_bits':float(np.mean(null_js)),
         'js4_quantile_95_bits':float(np.quantile(null_js,.95)),
         'max_abs_motif_mean':float(np.mean(null_v)),
         'note':'Exploratory Monte Carlo null distribution for iid fair binary series; not a universal biological cutoff.'},
      'continuous_direction':{'D_normalized':d_standardized(x),'D_reversed':d_standardized(x[::-1]),
        'D_shifted':d_standardized(x+5),'D_scaled':d_standardized(2*x),
        'binary_D':d_standardized(binary),'ramp_D':d_standardized(ramp),
        'ramp_reversed_D':d_standardized(ramp[::-1]),
        'note':'cyclic closure and normalization; invariant under positive affine scaling, not general transforms; abrupt circular joining can create artifacts'},
      'status':'Mathematical feature refinement; no perceptual or causal mechanism measured'
    }
    (OUT/'phase35_results.json').write_text(json.dumps(res,indent=2))
    print(json.dumps({k:v for k,v in res.items() if k!='four_gram_test'},indent=2))
    print('FOUR-GRAM',json.dumps(res['four_gram_test'],indent=2))

if __name__=='__main__':run()
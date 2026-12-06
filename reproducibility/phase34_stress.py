#!/usr/bin/env python3
"""UAD Phase 34 independent adversarial checks of Phase 33. ALL SIGNALS SYNTHETIC."""
import json, math, sys
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import GroupKFold
from sklearn.metrics import accuracy_score,log_loss
sys.path.insert(0,str(Path(__file__).resolve().parent))
from phase33_audit import encode
OUT=Path(__file__).resolve().parent

def d(x):
    x=np.asarray(x,dtype=float)
    return float(np.mean(x[:-1]**2*x[1:]-x[:-1]*x[1:]**2))

def score(X,y,g,cv=4):
    # compare models with identical training folds and trial-mean/test isolation
    f=encode(X)
    pr={k:np.zeros(len(y)) for k in f}
    for tr,te in GroupKFold(n_splits=cv).split(X,y,g):
        for k,z in f.items():
            m=make_pipeline(StandardScaler(),LogisticRegression(C=0.1,max_iter=250))
            m.fit(z[tr],y[tr]);pr[k][te]=m.predict_proba(z[te])[:,1]
    return {k: {'accuracy':float(accuracy_score(y,p>=.5)), 'log_loss':float(log_loss(y,p,labels=[0,1]))} for k,p in pr.items()}

def direction_fixture(noise,seed,nsubs=8,nper=24,cycles=8):
    rng=np.random.default_rng(seed)
    g=np.repeat(np.arange(nsubs),nper)
    y=np.hstack([rng.permutation(np.tile([0,1],nper//2)) for _ in range(nsubs)])
    a=np.array([0.,1.,2.]*cycles+[0.]);b=a[::-1]
    X=np.where(y[:,None]==0,a,b)[:,None,:].astype(float).copy()
    X+=rng.normal(0,noise,X.shape)
    return X,y,g

def random_walk_fixture(seed,nsubs=8,nper=24,t=30, confound=False):
    rng=np.random.default_rng(seed)
    g=np.repeat(np.arange(nsubs),nper);y=np.hstack([rng.permutation(np.tile([0,1],nper//2)) for _ in range(nsubs)])
    X=rng.normal(size=(len(y),1,t))
    if confound:
        # Synthetic label-correlated artifact of increasing amplitude, not causal brain time arrow
        X+= (2*y[:,None,None]-1)*np.linspace(0,2,t)[None,None,:]
    return X,y,g

def test():
    res={'metadata':{'phase':34,'data':'synthetic only','original_source':'Phase33/phase33_audit.py','seed_policy':'fixed disclosed integers','human_data_analyzed':False}}
    # exact identities
    a=np.array([0.,1.,2.,0.]); r=a[::-1]
    x=np.array([-.7,2.4,0.1,3.7,-1.3,0.6]);c=5.0;scale=2.0
    rng=np.random.default_rng(98)
    rev_err=max(abs(d(z)+d(z[::-1])) for z in [a,x,rng.normal(size=200)])
    scale_err=abs(d(scale*x)-scale**3*d(x))
    binary_max=max(abs(d(rng.integers(0,2,size=1000))) for _ in range(12))
    assert rev_err<1e-12 and scale_err<1e-11 and binary_max==0
    res['exact']={'time_reversal_max_abs_error':rev_err,'homogeneous_amplitude_scaling_max_abs_error':scale_err,'binary_statistic_max_abs':binary_max,'a_forward':d(a),'a_reverse':d(r),'reversal_pass':True}
    # Translation representation dependence (shifts not always invariant)
    res['coordinate_sensitivity']={'D_original':d(x),'D_plus_5':d(x+c),'D_scaled_2':d(x*scale),'translation_changes_D':bool(abs(d(x)-d(x+c))>1e-8),'amplitude_scales_as_cube':True}
    # A binary 3-gram antisymmetric count can detect some patterns D cannot.
    # It is not a universal arrow-of-time measure either.
    b=np.array([int(v) for v in '000001000111101010010100101110'])
    def motif(arr,motif):
        return sum(tuple(arr[i:i+len(motif)])==tuple(motif) for i in range(len(arr)-len(motif)+1))
    def third(arr): return (motif(arr,(0,0,1))-motif(arr,(1,0,0)))/(len(arr)-2)
    assert abs(d(b))==0 and third(b)!=0 and abs(third(b)+third(b[::-1]))<1e-12
    res['binary_repair']={'example_bits':''.join(map(str,b)),'D_original':d(b),'three_gram_forward':third(b),'three_gram_reversed':third(b[::-1]),'limit':'third-order motif count is still not universal and can be affected by endpoints/nonstationarity'}
    # exact construct nonstationary ramps with no stochastic causal feedback
    ramp=np.linspace(0,2,30)
    res['nonstationary_artifact']={'monotonic_ramp_D':d(ramp),'reversed_ramp_D':d(ramp[::-1]),'interpretation':'time-asymmetry from deterministic drift; not entropy production or consciousness'}
    # noise robustness multi-seed
    runs=[]
    for noise in [0.0,0.1,0.5,1.0,2.0,4.0]:
        for seed in range(4):
            X,y,g=direction_fixture(noise,34000+seed)
            v=score(X,y,g)
            runs.append({'noise_sigma':noise,'seed':seed,**v})
    summary=[]
    for n in [0.0,0.1,0.5,1.0,2.0,4.0]:
        rr=[k for k in runs if k['noise_sigma']==n]
        summary.append({'noise_sigma':n,'mean_state_accuracy':float(np.mean([q['state']['accuracy'] for q in rr])), 'mean_directional_accuracy':float(np.mean([q['directional']['accuracy'] for q in rr])), 'mean_directional_logloss':float(np.mean([q['directional']['log_loss'] for q in rr]))})
    res['noise_robustness']={'runs':runs,'summary':summary}
    # deliberately confounded label/time drift = high directional does not imply neuronal irreversibility
    X,y,g=random_walk_fixture(39011,confound=True)
    res['label_correlated_drift']={'cross_validated':score(X,y,g),'note':'labels associated with an imposed deterministic recording trend'}
    # null family repeated seeds: expected random fluctuations not single negative-control pass
    null=[]
    for seed in range(16):
        X,y,g=random_walk_fixture(seed+34000)
        null.append({'seed':seed,**score(X,y,g)})
    res['multi_seed_null']={'runs':null,'max_directional_accuracy':float(max(z['directional']['accuracy'] for z in null)),'mean_directional_accuracy':float(np.mean([z['directional']['accuracy'] for z in null])),'number_exceeding_60pct':int(sum(z['directional']['accuracy']>.6 for z in null))}
    # test data leakage: trials from a subject have constant labels but subject-specific baseline offset; group CV versus trial split
    from sklearn.model_selection import StratifiedKFold
    rng=np.random.default_rng(1122)
    nsubs,nper=16,24;g=np.repeat(np.arange(nsubs),nper);labs=rng.integers(0,2,nsubs);y=np.repeat(labs,nper)
    prototypes=rng.normal(0,3,size=(nsubs,1,30));X=prototypes[g]+rng.normal(0,0.15,size=(len(g),1,30))
    # richer fingerprint using full waveform to emphasize the difference; group vs trial split
    z=X.reshape(len(X),-1)
    def cv_raw(splitter,groups):
        p=np.zeros(len(y))
        for tr,te in splitter.split(z,y,groups):
            m=make_pipeline(StandardScaler(),LogisticRegression(C=5,max_iter=400))
            m.fit(z[tr],y[tr]);p[te]=m.predict_proba(z[te])[:,1]
        return float(accuracy_score(y,p>=.5))
    grouped=cv_raw(GroupKFold(n_splits=4),g)
    randomsplit=cv_raw(StratifiedKFold(n_splits=4,shuffle=True,random_state=11),None)
    res['participant_leakage']={'random_trial_split_accuracy':randomsplit,'held_out_subject_accuracy':grouped,'interpretation':'subject-specific waveform fingerprints permit leakage under random trial CV'}
    # Algebraic non-identifiability: matching observed joint distribution from two causal stories
    # Model direct R=X XOR E with 20% error; common-cause X=Z XOR E1, R=Z XOR E2 with each error ~.112701665 (2q(1-q)=.2)
    q=(1-math.sqrt(.6))/2
    assert abs(2*q*(1-q)-.2)<1e-12
    res['causal_nonidentifiability']={'direct_observed_agreement':.8,'common_cause_per_bit_error':q,'common_cause_observed_agreement':1-2*q*(1-q),'P_R1_do_X0_direct':.2,'P_R1_do_X1_direct':.8,'P_R1_do_X0_common_cause':.5,'P_R1_do_X1_common_cause':.5,'conclusion':'passive observed joint data cannot distinguish direct influence from latent common cause'}
    (OUT/'phase34_results.json').write_text(json.dumps(res,indent=2))
    print(json.dumps({k:res[k] for k in ['exact','coordinate_sensitivity','nonstationary_artifact','noise_robustness','label_correlated_drift','multi_seed_null','participant_leakage','causal_nonidentifiability'] if k!='noise_robustness' and k!='multi_seed_null'},indent=2))
    print('NOISE SUMMARY',json.dumps(summary,indent=2))
    print('NULL SUMMARY',res['multi_seed_null']['mean_directional_accuracy'],res['multi_seed_null']['max_directional_accuracy'])

if __name__=='__main__':test()
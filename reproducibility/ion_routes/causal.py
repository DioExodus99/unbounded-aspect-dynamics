"""Exact conditional detection after detachment and equivalent trajectory generators."""
from functools import lru_cache
from itertools import product
from math import asin,degrees,exp,sqrt
import numpy as np
from scipy.stats import binom,hypergeom
from physical import angle


@lru_cache(None)
def thresholds(n):
    # For each number positive in the minus arm, find the least plus-arm count
    # with positive sign and a two-sided exact p <= .05. n+1 means impossible.
    k=np.arange(n+1)
    lo=k.copy()
    hi=np.full(n+1,n+1)
    while (hi-lo>1).any():
        mid=(lo+hi)//2
        reject=(mid>k)&(2*hypergeom.cdf(k,2*n,mid+k,n)<=.05+1e-13)
        hi=np.where(reject,mid,hi)
        lo=np.where(reject,lo,mid)
    return hi


@lru_cache(None)
def power(n,d):
    k=np.arange(n+1)
    pp=(1+d)/2
    prob=binom.pmf(k,n,1-pp) @ binom.sf(thresholds(n)-1,n,pp)
    return float(prob)


def links():
    cases=[]
    for mech,r,c,t,n,f in product(("memory","common","mediated","injected"),(.5,2,6),(0,.15,.30),(1,4,12),(16,64,256,1024),(0,.5,1)):
        m=.2*exp(-t/3)
        common=c if mech!="memory" else 0.
        gain=.45*exp(-r)*(1-exp(-t/2)) if mech in ("mediated","injected") else 0.
        residual=.2*(1-exp(-t/2)) if mech=="injected" else 0.
        passive=f*((m+common)/2+gain+residual)
        before=f*(gain+residual)
        after=f*residual
        p=power(n,after)
        null=power(n,0.)
        cases.append(dict(phase=7344+len(cases),mechanism=mech,r=r,drive=c,delay=t,n_arm=n,fidelity=f,
                          passive_association=passive,open_effect=before,blocked_effect=after,
                          open_sphere_deg=degrees(asin(before)),blocked_sphere_deg=degrees(asin(after)),
                          open_detection=power(n,before),blocked_detection=p,null_positive_rate=null,
                          both_independent_readouts=p*p,artifact_both_independent=p*null))
    return cases


RULES=("hold","copy","xor")
POLICIES=("zero","one","switch_after_2","alternating","match_state","oppose_state")


def cue(policy,step,old):
    if policy=="match_state": return old
    if policy=="oppose_state": return 1-old
    return {"zero":0,"one":1,"switch_after_2":int(step>=2),"alternating":step%2}[policy]


def gate(rule,old,a):
    if rule=="hold": return old
    if rule=="copy": return a
    return np.bitwise_xor(old,a)


def paths_distribution(rule,policy,h,flip,opposite=False):
    mass=np.ones(1)
    for t in range(h):
        old=np.arange(len(mass))%2
        dest=gate(rule,old,np.bitwise_xor(cue(policy,t,old),int(opposite)))
        p=flip+(1-2*flip)*dest
        mass=np.column_stack([mass*(1-p),mass*p]).ravel()
    return mass


def taped(rule,policy,h,flip,identity_order):
    tapes=np.arange(2**h)
    prob=np.ones(len(tapes))
    old=np.zeros_like(tapes)
    path=np.zeros_like(tapes)
    # Carriers in this digital toy differ only by serial number. Their
    # binary charge signal is obtained from the common response table.
    for t in range(h):
        bit=(tapes>>(h-1-t))&1
        prob*=np.where(bit,flip,1-flip)
        signal=np.broadcast_to(cue(policy,t,old),old.shape)
        tag=identity_order[t%len(identity_order)]
        # Each distinct carrier realizes the same physical-to-logical interface.
        encoded=2*tag+signal
        old=gate(rule,old,encoded%2)^bit
        path=2*path+old
    return np.bincount(path,weights=prob,minlength=2**h)


@lru_cache(None)
def readout(h,c):
    K=np.ones((1,1))
    for _ in range(h): K=np.kron(K,[[c,1-c],[1-c,c]])
    return K


def futures():
    cases=[]
    for rule,noise,h,correct,policy in product(RULES,(0,.1,.3),(1,2,4,8),(.5,.75,1),POLICIES):
        p=paths_distribution(rule,policy,h,noise)
        a=taped(rule,policy,h,noise,[0,1,2,3])
        b=taped(rule,policy,h,noise,[11,10,9,8])
        k=readout(h,correct)
        obs=k@p
        alt=k@paths_distribution(rule,policy,h,noise,True)
        tape=k@a
        live=obs>0
        cases.append(dict(phase=9408+len(cases),rule=rule,flip=noise,horizon=h,
                          readout_correct=correct,policy=policy,
                          generator_tv=sum(abs(obs-tape))/2,generator_sphere_deg=angle(obs,tape),
                          relabelled_tv=sum(abs(k@b-tape))/2,intervention_tv=sum(abs(obs-alt))/2,
                          intervention_sphere_deg=angle(obs,alt),playback_intervention_tv=0.,
                          best_observed_path=obs.max(),best_latent_path=p.max(),
                          observed_entropy_bits=-sum(obs[live]*np.log2(obs[live]))))
    return cases

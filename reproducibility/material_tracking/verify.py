"""Cross-check saved tracking outputs directly from counts, using independent formulae."""
import argparse
import csv
import hashlib
import math
from pathlib import Path
import numpy as np

METHODS=("euclidean","DNE","probability_sphere","likelihood")
ROOT=Path(__file__).resolve().parents[2]


def read(out,name):
    with (out/(name+".tsv")).open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


def check(a,b):
    np.testing.assert_allclose(a,b,rtol=1e-9,atol=1e-9)


def independent_losses(samples,candidates):
    q=samples[:,None,:,:]/samples.sum(axis=-1)[:,None,:,None]
    p=candidates[None,:,:,:]
    delta=(q-p)**2
    affinity=(np.sqrt(q*p)).sum(axis=-1)
    stereoratio=delta[:,:,:,:2].sum(axis=-1)/((1+(q[:,:,:,:2]**2).sum(axis=-1))*
                                              (1+(p[:,:,:,:2]**2).sum(axis=-1)))
    return (delta.sum(axis=-1),4*np.arcsin(np.sqrt(stereoratio))**2,
            np.arccos(np.clip(affinity,-1,1))**2,-(q*np.log(p)).sum(axis=-1))


def shares(cost,axis):
    wins=np.abs(cost-cost.min(axis=axis,keepdims=True))<1e-10
    return wins/wins.sum(axis=axis,keepdims=True)


def verify_primary(out):
    counts=np.load(out/"observations.npz")["counts"]
    assert counts.shape==(2,3,5,128,18,3,3)
    assert (counts.sum(axis=-1)==[4,16,64]).all()
    assert np.all(counts[:,:,:,:,:,1:,:]>=counts[:,:,:,:,:,:-1,:])
    truth=np.asarray([[float(r[k]) for k in ("core","surface","fluid")] for r in read(out,"truth")]).reshape(2,5,18,3)
    rows=read(out,"tracking")
    assert len(rows)==288
    lookup={(r["shape"],float(r["fidelity"]),int(r["depth"]),r["schedule"],r["method"]):r for r in rows}
    for k,shape in enumerate(("nominal","weaker_delayed")):
        for j,f in enumerate((0.,.5,1.)):
            p=f*truth[0]+(1-f)/3
            for d,n in enumerate((4,16,64)):
                dist=[independent_losses(counts[k,j,h,:,:,d,:],p) for h in range(5)]
                for name,interval in (("every_tick",1),("every_third",3),("every_sixth",6),("endpoints",17)):
                    mask=(np.arange(18)%interval==0)
                    mask[-1]=True
                    for im,m in enumerate(METHODS):
                        tally=error=0.
                        for h in range(5):
                            probs=shares(np.cumsum(dist[h][im]*mask,axis=2),1)
                            est=(probs[:,:,:,None]*truth[0]).sum(axis=1)
                            tally+=probs[:,h,-1].mean()/5
                            error+=abs(est-truth[k,h]).sum(axis=-1).mean()/10
                        r=lookup[shape,f,n,name,m]
                        check([tally,error],[float(r["accuracy"]),float(r["online_tv"])])
                        if f==0 or name=="endpoints":
                            check(tally,.2)
    for r in read(out,"confusion"):
        check(sum(float(r[k]) for k in ("persistent","release_3","release_6","release_9","release_12")),1)


def verify_adaptation(out):
    base=np.array([12,3,1])/16
    offsets=(np.array([1,2,13])/16-base,np.array([4,10,2])/16-base)
    def model(a,delay,h):
        p=np.tile(base,(18,1))
        onset=3*h
        if h:
            raw=[.5*offsets[0],offsets[0]]+[offsets[0]]*delay+[offsets[1],.5*offsets[1]]
            p[onset:onset+len(raw)]+=a*np.array(raw)
        return p
    counts=np.load(out/"adaptation_counts.npz")["counts"]
    assert counts.shape==(4,5,256,18,3) and np.all(counts.sum(axis=-1)==16)
    published={(float(r["amplitude"]),int(r["extra_ticks"]),r["library"],r["method"]):r
               for r in read(out,"adaptation")}
    for lib,params in (("fixed",[(1,0)]),("variable",[(a,d) for a in (.25,.5,.75,1) for d in (0,1)])):
        candidates=np.array([model(a,d,h) for h in range(5) for a,d in params])
        for j,(a,d) in enumerate((a,d) for a in (.375,.625) for d in (0,1)):
            acc=np.zeros(4)
            marginal_accuracy=0.
            for h in range(5):
                # Handle one method at a time to limit memory use.
                losses=independent_losses(counts[j,h],candidates)
                for i,loss in enumerate(losses):
                    normalized=loss.sum(axis=2).reshape(256,5,len(params))
                    best=normalized.min(axis=-1)
                    if i==3 and lib=="variable":
                        from scipy.special import logsumexp
                        evidence=-logsumexp(-16*normalized,axis=2)+math.log(len(params))
                        risk=shares(evidence,1)[:,h].mean()
                        marginal_accuracy+=risk/5
                        if h==0:
                            check(1-risk,float(published[a,d,lib,"marginal_likelihood"]["false_alarm"]))
                    frac=shares(best,1)[:,h].mean()
                    acc[i]+=frac/5
                    if h==0:
                        check(1-frac,float(published[a,d,lib,METHODS[i]]["false_alarm"]))
            if lib=="variable":
                check(marginal_accuracy,float(published[a,d,lib,"marginal_likelihood"]["accuracy"]))
            for i,m in enumerate(METHODS):
                check(acc[i],float(published[a,d,lib,m]["accuracy"]))


def verify_other(out):
    for line in (out/"SHA256SUMS").read_text().splitlines():
        digest,name=line.split("  ",1)
        assert hashlib.sha256((out/name).read_bytes()).hexdigest()==digest
    empirical=read(out,"measured_path")
    peaks=[int(round(float(r["crystalline_fraction"])*100)) for r in empirical]
    assert peaks==[3,13,7,39,43,55,78]
    by_hour={2:.39,4:.43,8:.55,30:.78}
    for r in read(out,"measured_reconstruction"):
        a,b,t=map(float,(r["left_hour"],r["right_hour"],r["test_hour"]))
        w=(t-a)/(b-a)
        p,q=by_hour[a],by_hour[b]
        # The fraction of the second coordinate of the rotated unit vector is sin²(phi).
        angle=lambda z: math.atan2(math.sqrt(z),math.sqrt(1-z))
        y=((1-w)*math.sqrt(p)+w*math.sqrt(q))**2
        x=((1-w)*math.sqrt(1-p)+w*math.sqrt(1-q))**2
        pred={"persistence":p,"fraction":p+w*(q-p),"sphere_arc":math.sin(angle(p)+w*(angle(q)-angle(p)))**2,
              "sphere_chord":y/(x+y)}[r["method"]]
        check(100*abs(by_hour[t]-pred),float(r["absolute_error_pp"]))
    identity=read(out,"identity_control")
    for left,right in zip(identity[:3],identity[3:]):
        assert all(left[k]==right[k] for k in left if k not in ("model",) and not k.startswith("parent_"))
    assert all(identity[1][f"parent_{i}"]!=identity[4][f"parent_{i}"] for i in range(1,7))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("out",nargs="?",type=Path,default=ROOT/"results/material_tracking")
    out=parser.parse_args().out
    verify_other(out)
    verify_primary(out)
    verify_adaptation(out)
    print("Verified Figure 1E interpolation, all 288 primary comparisons, 36 adaptation comparisons, count inventories and the identity counterexample.")

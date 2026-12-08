"""Compare UAD and standard trackers on observed Sr fractions and labeled mock paths."""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(ROOT))
from reproducibility.growth.empirical import dne

METHODS = ("euclidean","DNE","probability_sphere","likelihood")
DEPTHS = (4,16,64)
FIDELITIES = (0.,.5,1.)
SHAPES = ("nominal","weaker_delayed")
HISTORIES = ("persistent","release_3","release_6","release_9","release_12")
SCHEDULES = {"every_tick":list(range(18)), "every_third":[0,3,6,9,12,15,17],
             "every_sixth":[0,6,12,17], "endpoints":[0,17]}
REPS = 128


def save(path,rows):
    def printable(v):
        return f"{v:.12g}" if isinstance(v,(np.floating,float)) else v
    with path.open("w",newline="") as f:
        writer=csv.DictWriter(f,rows[0],delimiter="\t",lineterminator="\n")
        writer.writeheader()
        for r in rows:
            writer.writerow({k:printable(v) for k,v in r.items()})


def empirical(out):
    with (HERE/"gal_figure1e.tsv").open() as f:
        obs=list(csv.DictReader(f,delimiter="\t"))
    last=None
    path=[]
    for row in obs:
        p=float(row["crystalline_fraction"])
        angle=np.degrees(np.arcsin(np.sqrt(p)))
        path.append(dict(**row,root_angle_degrees=angle,step_angle_degrees=0 if last is None else angle-last))
        last=angle
    save(out/"measured_path.tsv",path)
    chase=[(float(r["displayed_time"].split()[0]),float(r["crystalline_fraction"]))
           for r in obs if r["stage"]=="chase"]
    fits=[]
    for i in (1,2):
        (a,p),(t,y),(b,q)=chase[i-1:i+2]
        w=(t-a)/(b-a)
        u=(1-w)*np.sqrt([1-p,p])+w*np.sqrt([1-q,q])
        phi=(1-w)*np.arcsin(np.sqrt(p))+w*np.arcsin(np.sqrt(q))
        for method,pred in (("persistence",p),("fraction",(1-w)*p+w*q),
                            ("sphere_arc",np.sin(phi)**2),("sphere_chord",u[1]**2/(u@u))):
            fits.append(dict(test_hour=t,left_hour=a,right_hour=b,method=method,
                             predicted=pred,observed=y,absolute_error_pp=100*abs(pred-y)))
    save(out/"measured_reconstruction.tsv",fits)


def family(amplitude,extra_ticks):
    base=np.array([12,3,1])/16
    released=np.array([1,2,13])/16
    caught=np.array([4,10,2])/16
    ps=np.tile(base,(5,18,1))
    sequence=np.array([(base+released)/2,released,caught,(caught+base)/2])
    sequence=np.concatenate([sequence[:2],np.tile(released,(extra_ticks,1)),sequence[2:]])
    sequence=base+amplitude*(sequence-base)
    for i,onset in enumerate((3,6,9,12),1):
        ps[i,onset:onset+len(sequence)]=sequence
    assert np.allclose(ps.sum(axis=-1),1) and np.all(ps[:,17]==base)
    return ps


def paths(shape):
    return family(1.,0) if shape=="nominal" else family(.5,1)


def draw_counts():
    # shape, fidelity, true history, replicate, tick, nested depth, compartment
    counts=np.empty((2,3,5,REPS,18,3,3),dtype=np.uint8)
    for k,shape in enumerate(SHAPES):
        for j,f in enumerate(FIDELITIES):
            probs=f*paths(shape)+(1-f)/3
            for h,q in enumerate(probs):
                rng=np.random.default_rng(np.random.SeedSequence([7055,k,j,h]))
                accum=np.zeros((REPS,18,3),dtype=np.uint8)
                for d,extra in enumerate((4,12,48)):
                    for tick,p in enumerate(q):
                        accum[:,tick]+=rng.multinomial(extra,p,size=REPS).astype('u1')
                    counts[k,j,h,:,:,d,:]=accum
    return counts


def square_arc(a,b):
    chord=np.linalg.norm(a-b,axis=-1)
    return (2*np.arcsin(np.minimum(1,chord/2)))**2


def losses(count,depth,expected):
    obs=count[:,None,:,:]/depth
    ref=expected[None,:,:,:]
    return {
        "euclidean":np.sum((obs-ref)**2,axis=-1),
        "DNE":square_arc(dne(obs[...,0],obs[...,1]),dne(ref[...,0],ref[...,1])),
        "probability_sphere":square_arc(np.sqrt(obs),np.sqrt(ref)),
        "likelihood":-np.sum(count[:,None,:,:]*np.log(ref),axis=-1)
    }


def track(loss,lib,truth,ticks):
    # Candidate selection only sees observations through the present tick.
    mask=np.zeros(18)
    mask[ticks]=1
    costs=np.cumsum(loss*mask,axis=2)
    best=np.abs(costs-costs.min(axis=1,keepdims=True))<1e-9
    weights=best/best.sum(axis=1,keepdims=True)
    estimates=np.einsum("rht,htc->rtc",weights,lib)
    tv=np.sum(abs(estimates-truth),axis=-1)/2
    return weights[:,:,-1],tv


def simulation(out):
    draws=draw_counts()
    np.savez_compressed(out/"observations.npz",counts=draws)
    lib=paths("nominal")
    summaries,confusion,trajectories,paired=[],[],[],[]
    for k,shape in enumerate(SHAPES):
        full=paths(shape)
        for j,f in enumerate(FIDELITIES):
            calibrated=f*lib+(1-f)/3
            for d,n in enumerate(DEPTHS):
                # Cache the four rules once; the alternative schedules only mask frames.
                by_history=[losses(draws[k,j,h,:,:,d,:],n,calibrated) for h in range(5)]
                for schedule,ticks in SCHEDULES.items():
                    settings=dict(shape=shape,fidelity=f,depth=n,schedule=schedule)
                    outputs={}
                    for method in METHODS:
                        scores,errors=[],[]
                        for h in range(5):
                            weights,tv=track(by_history[h][method],lib,full[h],ticks)
                            scores.append(weights[:,h])
                            errors.append(tv)
                            confusion.append(dict(**settings,method=method,truth=HISTORIES[h],
                                                  **dict(zip(HISTORIES,weights.mean(axis=0)))))
                        scores=np.array(scores)
                        errors=np.array(errors)
                        summaries.append(dict(**settings,method=method,n=5*REPS,
                                              accuracy=scores.mean(),online_tv=errors.mean()))
                        for t in range(18):
                            trajectories.append(dict(**settings,method=method,tick=t,
                                                     observed=int(t in ticks),online_tv=errors[:,:,t].mean()))
                        outputs[method]=(scores,errors.mean(axis=-1))
                    if f==1 and n==16 and schedule=="every_tick":
                        rng=np.random.default_rng(705500+k)
                        for method in ("DNE","probability_sphere","euclidean"):
                            for m,metric in enumerate(("accuracy","online_tv")):
                                deltas=outputs[method][m]-outputs["likelihood"][m]
                                # Resample replicates within each true history, retaining method pairing.
                                idx=rng.integers(0,REPS,size=(2500,5,REPS))
                                boot=deltas[np.arange(5)[None,:,None],idx].mean(axis=(1,2))
                                lo,hi=np.quantile(boot,[.025,.975])
                                paired.append(dict(shape=shape,method=method,metric=metric,
                                                   difference=deltas.mean(),lower=lo,upper=hi))
    save(out/"tracking.tsv",summaries)
    save(out/"confusion.tsv",confusion)
    save(out/"online.tsv",trajectories)
    save(out/"paired.tsv",paired)
    truthrows=[]
    for shape in SHAPES:
        for h,path in enumerate(paths(shape)):
            for t,p in enumerate(path):
                truthrows.append(dict(shape=shape,history=HISTORIES[h],tick=t,core=p[0],surface=p[1],fluid=p[2]))
    save(out/"truth.tsv",truthrows)


def adaptation(out):
    variants=[family(a,d)[1:] for a in (.25,.50,.75,1.) for d in (0,1)]
    varying=np.concatenate([paths("nominal")[:1],*variants])
    test_shapes=[(a,d) for a in (.375,.625) for d in (0,1)]
    draws=np.empty((4,5,256,18,3),dtype="u1")
    rows=[]
    for j,(a,d) in enumerate(test_shapes):
        reality=family(a,d)
        for h,series in enumerate(reality):
            rng=np.random.default_rng(np.random.SeedSequence([705501,j,h]))
            for tick,p in enumerate(series):
                draws[j,h,:,tick]=rng.multinomial(16,p,size=256)
        for name,library in (("fixed",paths("nominal")),("variable",varying)):
            results={method:[] for method in METHODS}
            if name=="variable":
                results["marginal_likelihood"]=[]
            for h in range(5):
                for method,loss in losses(draws[j,h],16,library).items():
                    final=loss.sum(axis=2)
                    if name=="variable":
                        # Collapse each change-onset class to its best-fitting nuisance parameters.
                        nuisance=final[:,1:].reshape(256,8,4)
                        changed=nuisance.min(axis=1)
                        if method=="likelihood":
                            # Post-hoc conventional control: average the eight equally weighted
                            # likelihoods within each onset, keeping equal priors over histories.
                            evidence=changed-np.log(np.exp(changed[:,None,:]-nuisance).mean(axis=1))
                            marginal=np.column_stack([final[:,0],evidence])
                            tied=abs(marginal-marginal.min(axis=1,keepdims=True))<1e-9
                            results["marginal_likelihood"].append((tied/tied.sum(axis=1,keepdims=True)).mean(axis=0))
                        final=np.column_stack([final[:,0],changed])
                    ties=abs(final-final.min(axis=1,keepdims=True))<1e-9
                    probs=ties/ties.sum(axis=1,keepdims=True)
                    results[method].append(probs.mean(axis=0))
            for method,mat in results.items():
                acc=np.asarray(mat).diagonal().mean()
                rows.append(dict(amplitude=a,extra_ticks=d,library=name,method=method,
                                 n=1280,accuracy=acc,false_alarm=1-mat[0][0]))
    save(out/"adaptation.tsv",rows)
    np.savez_compressed(out/"adaptation_counts.npz",counts=draws)


def figure(out):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.ticker import PercentFormatter
    fig,(a,b)=plt.subplots(1,2,figsize=(10.4,4.4),layout="constrained")
    for idx,(label,color) in enumerate((("Core","#2d697a"),("Surface","#b55522"),("Fluid","#67518b"))):
        a.plot(range(18),paths("nominal")[2,:,idx],color=color,label=label,lw=2.4)
    a.set(title="Where the parent tag goes in one model",xlabel="Model tick",ylabel="Fraction of parent material")
    a.legend(frameon=False)
    a.set_xticks([0,3,6,9,12,15,17])
    with (out/"tracking.tsv").open() as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    names=("every_tick","every_third","every_sixth","endpoints")
    x=np.arange(4)
    for shape,label,color in (("nominal","Expected path","#2d697a"),("weaker_delayed","Weaker, delayed path","#b55522")):
        series={r["schedule"]:float(r["accuracy"]) for r in rows if r["fidelity"]=="1" and r["depth"]=="16"
                and r["method"]=="probability_sphere" and r["shape"]==shape}
        b.plot(x,[series[n] for n in names],marker="o",lw=2.4,color=color,label=label)
    b.axhline(.2,color="#626262",ls=":",label="Chance")
    b.set(title="Can the sphere recover the history?",xlabel="Observation schedule",ylabel="Correct history")
    b.set_xticks(x,labels=["Every tick","Every 3rd","Every 6th","Ends only"])
    b.legend(frameon=False)
    for axis in (a,b):
        axis.set_ylim(0,1.04)
        axis.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
        axis.grid(axis="y",alpha=.2)
        axis.spines[["right","top"]].set_visible(False)
    fig.savefig(out/"tracking.png",dpi=145,metadata={"Software":"UAD material tracking"})
    plt.close(fig)


def identities(out):
    # Identifiers are persistent. Swap named particles between compartments
    # while keeping all observed counts, including ancestry counts, unchanged.
    rows=[]
    fixed=np.array([0,0,1,1,2,2])
    swap=np.roll(fixed,2)
    for model,path in (("stayed",[fixed,fixed,fixed]),("exchanged",[fixed,swap,fixed])):
        for t,locations in enumerate(path):
            counts=np.bincount(locations,minlength=3)
            p=counts/counts.sum()
            sphere=dne(p[0],p[1])
            rows.append(dict(model=model,tick=t,
                             **{f"parent_{i+1}":("core","surface","fluid")[k] for i,k in enumerate(locations)},
                             core=counts[0],surface=counts[1],fluid=counts[2],
                             dne_x=sphere[0],dne_y=sphere[1],dne_z=sphere[2],
                             root_core=np.sqrt(p[0]),root_surface=np.sqrt(p[1]),root_fluid=np.sqrt(p[2])))
    save(out/"identity_control.tsv",rows)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=ROOT/"results/material_tracking")
    out=ap.parse_args().out
    out.mkdir(parents=True,exist_ok=True)
    empirical(out)
    simulation(out)
    identities(out)
    adaptation(out)
    figure(out)
    files=sorted(p for p in out.iterdir() if p.is_file() and p.name!="SHA256SUMS")
    (out/"SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files))


if __name__=="__main__":
    main()

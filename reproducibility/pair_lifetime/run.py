"""Generate and score the 1,000 pre-specified synthetic ion-pair lifetime cases."""
import argparse
import gzip
from pathlib import Path

import numpy as np
import pandas as pd

from model import FREQ, dual_point, fit_spectrum, loss_shape, rate_fit

HERE=Path(__file__).resolve().parent
OUT=HERE.parents[1]/"results/pair_lifetime"
SPANS=(.08,.20,.50,1.00)
CONDITIONS=("clean","moderate","strong_mask","rotation_changes","biased_K")


def tsv(frame,path):
    frame.to_csv(path,sep="\t",index=False,float_format="%.12g",na_rep="NA")


def source_noise(salt,draw,span_id):
    return np.random.default_rng([15159,11,salt,draw,span_id]).normal(size=(6,len(FREQ)))


def cases(out):
    systems=pd.read_csv(HERE/"source_systems.tsv",sep="\t")
    rows,curves,controls,questions=[],[],[],[]
    for salt,s in enumerate(systems.itertuples()):
        spectra,indices=[],[]
        for span_id,max_x in enumerate(SPANS):
            x=np.linspace(.01,max_x,6)
            for condition in CONDITIONS:
                for draw in range(1,11):
                    phase=15159+len(rows)
                    rng=np.random.default_rng([15159,7,salt,draw])
                    scale=np.exp(rng.uniform(np.log(.8),np.log(1.25),3))
                    rot,kon,koff=np.array([s.tau_rot_ps/1000,s.kon_per_M_ns,s.koff_per_ns])*scale
                    K=kon/koff
                    K_input=K*(1.5 if condition=="biased_K" else 1)
                    rotation=rot*(1+.75*x) if condition=="rotation_changes" else np.full(6,rot)
                    rates=1/rotation+koff+kon*x
                    tau=1/rates
                    ratio={"clean":0,"strong_mask":30}.get(condition,1)
                    B=ratio/2/(2*np.pi*tau)
                    expected=loss_shape(tau)+B[:,None]/FREQ
                    sd=0 if condition=="clean" else .02
                    obs=expected+sd*np.maximum(expected,.05)*source_noise(salt,draw,span_id)
                    indices.append(phase)
                    spectra.append(obs)
                    fits=[fit_spectrum(o) for o in obs]
                    fitted_rates=1/np.array([v[0] for v in fits])
                    hit=any(v[3] for v in fits)
                    lifetime=1/koff
                    row=dict(phase=phase,system=s.system,max_free_M=max_x,condition=condition,draw=draw,
                             true_lifetime_ns=lifetime,true_rot0_ns=rot,true_kon_per_M_ns=kon,
                             true_koff_per_ns=koff,K_input_per_M=K_input,
                             spectrum_boundary=hit,naive_lifetime_ns=1/fitted_rates[0],
                             naive_success=abs(np.log((1/fitted_rates[0])/lifetime))<=np.log(2))
                    for geometry in ("ordinary","sphere"):
                        fit=rate_fit(x,fitted_rates,K_input,geometry)
                        estimate=fit["lifetime_ns"]
                        unresolved=hit or fit["boundary"]
                        err=abs(np.log(estimate/lifetime)) if np.isfinite(estimate) else np.inf
                        row.update({geometry+"_ns":estimate,geometry+"_unresolved":unresolved,
                                    geometry+"_abs_log_error":err if not unresolved else np.nan,
                                    geometry+"_success":bool(not unresolved and err<=np.log(2))})
                        if geometry=="sphere":
                            point=dual_point(fit["rate_sum"],fit["shape_g"],len(x))
                            row.update(dne_x=point[0],dne_y=point[1],dne_z=point[2],
                                       fitted_rate_sum=fit["rate_sum"],fitted_shape_g=fit["shape_g"])
                    rows.append(row)
                    for j,(tf,amp,conductor,boundary) in enumerate(fits):
                        curves.append(dict(phase=phase,index=j,free_M=x[j],true_tau_ip_ns=tau[j],
                                           fitted_tau_ip_ns=tf,fitted_pair_amplitude=amp,
                                           fitted_conductivity_coefficient=conductor,boundary=boundary))
                    # At fixed rotation, split the identical intercept two ways.
                    if condition=="clean":
                        b0=1/rot+koff
                        alt=b0/4
                        r1=b0-alt+alt+kon*x
                        r2=b0-3*alt+3*alt+kon*x
                        controls.append(dict(phase=phase,system=s.system,draw=draw,max_free_M=max_x,
                                             lifetime_a_ns=1/alt,lifetime_b_ns=1/(3*alt),
                                             rotational_rate_a=b0-alt,rotational_rate_b=b0-3*alt,
                                             max_rate_delta=np.max(abs(r1-r2)),
                                             max_root_profile_delta=np.max(abs(np.sqrt(r1/r1.sum())-np.sqrt(r2/r2.sum()))),
                                             max_dne_delta=np.max(abs(dual_point(r1.sum(),kon*np.ptp(x)/r1.mean(),len(x)) -
                                                                      dual_point(r2.sum(),kon*np.ptp(x)/r2.mean(),len(x)))),
                                             max_loss_delta=np.max(abs(loss_shape(1/r1)-loss_shape(1/r2)))))
                    verdict="unresolved" if row["sphere_unresolved"] else ("within a factor of two" if row["sphere_success"] else "outside a factor of two")
                    qa=(("Who supplied the physical scales?",f"The 1995 Table 1 fit for {s.salt} in {s.solvent} anchored draw {draw}."),
                        ("What duration was tested?",f"The simulated mean time to breakup was {lifetime:.5g} ns."),
                        ("Where was the case placed?",f"Six free-ion sums from 0.01 to {max_x:.2f} mol/L in the {condition} scenario."),
                        ("Why can the dielectric time differ?",f"Rotation, breakup and formation affect the signal. The lowest-concentration fitted dielectric time was {row['naive_lifetime_ns']:.5g} ns."),
                        ("When does the inference apply?", "At the modeled equilibrium conditions under a one-step memoryless breakup rule. No time-resolved pair track is observed."),
                        ("How did the two estimates compare?",f"Ordinary {row['ordinary_ns']:.5g} ns (unresolved={row['ordinary_unresolved']}); sphere {row['sphere_ns']:.5g} ns (unresolved={row['sphere_unresolved']})."),
                        ("If the equilibrium anchor is unknown, what follows?",f"A unique breakup time cannot be recovered from a constant-rotation rate curve alone. With the supplied anchor the sphere result was {verdict}."))
                    questions.extend(dict(phase=phase,question=q,answer=a) for q,a in qa)
        np.savez_compressed(out/("spectra_"+s.system+".npz"),phase=np.array(indices),
                            frequency_GHz=FREQ,loss=np.array(spectra))
    df=pd.DataFrame(rows)
    tsv(df,out/"phases.tsv")
    tsv(pd.DataFrame(curves),out/"relaxation_fits.tsv")
    tsv(pd.DataFrame(controls),out/"same_signal.tsv")
    with (out/"questions.tsv.gz").open("wb") as f,gzip.GzipFile(filename="",fileobj=f,mode="wb",mtime=0) as g:
        g.write(pd.DataFrame(questions).to_csv(sep="\t",index=False).encode())
    summary=[]
    for keys in (["condition"],["system","condition"],["max_free_M","condition"]):
        for key,v in df.groupby(keys):
            name=dict(zip(keys,key if isinstance(key,tuple) else (key,)))
            line=dict(**name,n=len(v),naive_successes=int(v.naive_success.sum()))
            for geo in ["ordinary","sphere"]:
                line.update({geo+"_successes":int(v[geo+"_success"].sum()),
                             geo+"_unresolved":int(v[geo+"_unresolved"].sum()),
                             geo+"_median_abs_log":v[geo+"_abs_log_error"].median()})
            summary.append(line)
    tsv(pd.DataFrame(summary),out/"summary.tsv")
    primary=df[df.condition=="moderate"].copy()
    primary["delta"]=primary.sphere_success.astype(int)-primary.ordinary_success.astype(int)
    block=primary.groupby(["system","draw"]).delta.mean().unstack().to_numpy()
    boot_rng=np.random.default_rng(16158)
    ids=boot_rng.integers(10,size=(10000,len(systems),10))
    boots=block[np.arange(len(systems))[None,:,None],ids].mean(axis=(1,2))
    low,high=np.quantile(boots,[.025,.975])
    tsv(pd.DataFrame([dict(cases=len(primary),paired_success_difference=block.mean(),
                           bootstrap_low=low,bootstrap_high=high,
                           sphere_only=int((primary.sphere_success & ~primary.ordinary_success).sum()),
                           ordinary_only=int((~primary.sphere_success & primary.ordinary_success).sum()))]),out/"primary.tsv")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=OUT)
    dest=parser.parse_args().out
    dest.mkdir(parents=True,exist_ok=True)
    cases(dest)

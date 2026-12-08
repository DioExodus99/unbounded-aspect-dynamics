"""Generate the 3,000 indexed phase records, controls, summary and chart."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from collections import defaultdict
from statistics import mean

import numpy as np

from causal import futures,links
from physical import human,pump,pump_controls,plotted_fecal
from families import families

ROOT=Path(__file__).resolve().parents[2]


def tab(path,rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,rows[0],delimiter="\t",lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k:format(float(v),".12g") if isinstance(v,(float,np.floating)) else v for k,v in r.items()})


def details(family,r):
    if family=="human":
        t=r["days"]
        title=f"Study column {r['column']} · {t:.4g} days"
        result=(f"Reconstructed tracer fractions were urine {r['urine']:.5f}, endogenous fecal {r['endogenous_fecal']:.5f}, "
                f"slow bone {r['slow_bone']:.5f}. Cross-person total variation error was standard {r['standard_tv']:.5f}, sphere {r['sphere_tv']:.5f}.")
        questions=[f"Who contributed source column {r['column']} in the {r['group']} group?",
                   "What fraction of the reconstructed injected tracer is in each destination?",
                   "Where does the model send material leaving the four exchanging pools?",
                   "Why does total fecal calcium include material other than injected tracer?",
                   f"When sampled at {t:.4g} days, which destinations have accumulated appreciable mass?",
                   "How well do ordinary and square-root group means predict this participant's reconstructed proportions?",
                   "If distinct internal networks fit the same observations, which tissue assignment remains uncertain?"]
    elif family=="links":
        title=f"{r['mechanism']} · separation {r['r']} · delay {r['delay']} · drive {r['drive']} · n {r['n_arm']} · fidelity {r['fidelity']}"
        result=(f"Passive association {r['passive_association']:.4f}. Blocked intervention difference {r['blocked_effect']:.4f}, "
                f"sphere angle {r['blocked_sphere_deg']:.3f}°. Probability of two independent positive blocked readouts {r['both_independent_readouts']:.4f}.")
        questions=[f"Who receives the signal in the {r['mechanism']} model?",
                   "What change at the receiver follows a randomized change at the source?",
                   f"Where is the receiver at a separation of {r['r']} screening lengths?",
                   f"Why could an inherited state or a common drive of {r['drive']} explain passive agreement?",
                   f"When the known path is blocked at delay {r['delay']}, what response remains?",
                   f"How informative are {r['n_arm']} observations per arm at fidelity {r['fidelity']}?",
                   "If the effect repeats on a second independent instrument, which unblocked physical paths could still explain it?"]
    elif family=="energy":
        title=f"Na ratio {r['na_ratio']} · K ratio {r['k_ratio']} · {r['vm_mV']} mV · {r['T_K']} K · ATP {r['ATP_kJ_mol']} kJ/mol"
        result=(f"Reversible work {r['total_work']:.3f} kJ/mol, with an available margin of {r['margin']:.3f} kJ/mol. "
                f"UAD work direction ({r['root_sodium']:.3f}, {r['root_potassium']:.3f}, {r['root_electric']:.3f}).")
        questions=["Who supplies the chemical work for the modeled pump cycle?",
                   f"What work is required at Na and K concentration ratios {r['na_ratio']} and {r['k_ratio']}?",
                   "Where do three sodium ions and two potassium ions move?",
                   "Why does exchanging five ions move one net positive charge outward?",
                   f"When {r['ATP_kJ_mol']} kJ/mol is available, is net forward cycling thermodynamically allowed?",
                   "How does the sphere divide the total work among sodium, potassium and membrane voltage?",
                   "If the work direction stays fixed as ATP availability changes, which scalar must still be measured?"]
    else:
        title=f"{r['rule']} · {r['policy']} · {r['horizon']} ticks · flip {r['flip']} · readout {r['readout_correct']}"
        result=(f"Generator TV {r['generator_tv']:.4g}. Cue-intervention TV {r['intervention_tv']:.4f}, "
                f"sphere separation {r['intervention_sphere_deg']:.3f}°. Best complete observed-path probability {r['best_observed_path']:.4f}.")
        questions=[f"Who has access to the noise tape used by the {r['rule']} rule?",
                   "What probability does the best complete-path forecast achieve?",
                   "Where does provenance of an interchangeable carrier enter the observable logic?",
                   "Why can an incrementally generated trajectory and a fixed tape have the same observational law?",
                   f"When the cue is reversed over {r['horizon']} ticks, does the responsive output change?",
                   f"How much of that difference can a readout with correctness {r['readout_correct']} preserve?",
                   "If a playback and a responsive system agree initially, which intervention can separate them?"]
    assert [q.split()[0] for q in questions]==["Who","What","Where","Why","When","How","If"]
    return title,result,questions


def summarize(h,obs,l,e,paths,packets):
    last=[r for r in h if r["days"]==20 and r["group"]=="reference"]
    av=lambda rows,key:mean(float(r[key]) for r in rows)
    s={"phase_count":len(h)+len(l)+len(e)+len(paths),
       "day20_young":{k:av(last,k) for k in ("urine","endogenous_fecal","slow_bone","pool1","pool2","pool3","pool4")},
       "human_tv":{group:{k:av([r for r in h if r["group"]==group],k) for k in ("standard_tv","sphere_tv")} for group in ("reference","pilot")},
       "measured_urine_share_error":{group:{k:av([r for r in obs if r["group"]==group],k) for k in ("standard_error","sphere_error")} for group in ("reference","pilot")},
       "daily_urine_young":av(obs[:10],"urine_g_day"),"daily_feces_young":av(obs[:10],"feces_g_day"),
       "forward_feasible":sum(r["forward_feasible"] for r in e),
       "work_range":[min(r["total_work"] for r in e),max(r["total_work"] for r in e)],
       "positive_blocked_true_effects":{mech:sum(r["blocked_effect"]>0 for r in l if r["mechanism"]==mech) for mech in ("memory","common","mediated","injected")},
       "generator_max_tv":max(r["generator_tv"] for r in paths),
       "carrier_max_tv":max(r["relabelled_tv"] for r in paths),
       "positive_intervention_tv":sum(bool(r["intervention_tv"]>1e-11) for r in paths),
       "positive_deterministic_perfect_readout":sum(bool(r["intervention_tv"]>1e-11) for r in paths if r["flip"]==0 and r["readout_correct"]==1),
       "joint_bounds_checked":len(packets)}
    return s


def chart(out,h,p):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.ticker import PercentFormatter
    fig,(a,b)=plt.subplots(1,2,figsize=(10.5,4.3),layout="constrained")
    groups=defaultdict(list)
    for r in h:
        if r["group"]=="reference":groups[r["days"]].append(r)
    for name,label,color in (("urine","Urinary","#276e80"),("endogenous_fecal","Endogenous fecal","#9f542d"),("slow_bone","Slow bone pool","#755098")):
        a.plot(list(groups),[mean(r[name] for r in rows) for rows in groups.values()],label=label,color=color,lw=2.5)
    a.set(xlabel="Days after tracer entered circulation",ylabel="Fraction of injected calcium",title="Human tracer reconstruction")
    a.legend(frameon=False)
    for fidelity,col in ((.5,"#777777"),(.75,"#9f542d"),(.9,"#755098"),(1,"#276e80")):
        rs=[r for r in p if r["event_probability"]==.5 and r["readout_correct"]==fidelity]
        b.plot([r["windows"] for r in rs],[r["joint_exact_error"] for r in rs],color=col,label=f"{fidelity:.0%} correct",marker="o",lw=2)
    b.set(xlabel="Paired observation windows",ylabel="Classification error",title="Do sodium and potassium move together?")
    b.legend(frameon=False,loc="upper right",bbox_to_anchor=(1,.92)); b.set_xticks([1,4,16])
    for ax in (a,b):
        ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0));ax.grid(axis="y",alpha=.2)
        ax.spines[["top","right"]].set_visible(False)
    fig.savefig(out/"ion_routes.png",dpi=140,metadata={"Software":"UAD ion routes"})
    plt.close(fig)
    with (out/"ion_families.tsv").open() as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    fig,axes=plt.subplots(1,2,figsize=(10.3,4.2),sharey=True,layout="constrained")
    for ax,(a_,b_,title) in zip(axes,((.8,.2,"Different Na/K compositions"),(.5,.5,"Identical Na/K compositions"))):
        for code,label,color in (("pump","Pump response","#276e80"),("pump_and_marker","Pump and parent marker","#925020")):
            data=[r for r in rows if float(r["family_A_Na"])==a_ and float(r["family_B_Na"])==b_
                  and r["observation"]==code and float(r["pump_species_accuracy"])==.9]
            ax.plot([int(r["ions"]) for r in data],[float(r["root_accuracy"]) for r in data],
                    label=label,color=color,marker="o",lw=2.4)
        ax.set(xlabel="Detached ions sampled",title=title,ylim=(.475,1.025))
        ax.set_xticks([1,4,16]);ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
        ax.grid(axis="y",alpha=.18);ax.spines[["top","right"]].set_visible(False)
    axes[0].set_ylabel("Correct parent family on the UAD sphere")
    axes[1].legend(frameon=False,loc="center right")
    fig.savefig(out/"ion_families.png",dpi=140,metadata={"Software":"UAD ion routes"})
    plt.close(fig)


def main(out):
    phases=out/"phases";phases.mkdir(parents=True,exist_ok=True)
    h,obs=human();l=links();e=pump();f=futures();p,sel,species=pump_controls()
    blocks={"human":h,"links":l,"energy":e,"futures":f}
    controls=dict(measured=obs,paired_pump=p,selectivity=sel,species=species)
    controls["ion_families"]=families()
    controls["measured_figure3c"]=plotted_fecal()
    controls["flux_covariance"]=[dict(mean_cycles_per_window=mu,mean_na_out=3*mu,mean_k_in=2*mu,na_variance=9*mu,
                                      k_variance=4*mu,shared_covariance=6*mu,independent_covariance=0)
                                 for mu in (0,.5,1,4)]
    for k,rows in {**blocks,**controls}.items():tab(out/(k+".tsv"),rows)
    index=[];vols=defaultdict(list)
    for name,rows in blocks.items():
        for r in rows:
            n=r["phase"];start=7056+(n-7056)//50*50
            vol=f"{start}-{start+49}.md"
            title,result,qs=details(name,r)
            vols[vol].append(f"## Phase {n}\n\n**{title}**\n\n{result}\n\n"+"\n".join("- "+q for q in qs))
            index.append(dict(phase=n,family=name,file="phases/"+vol,anchor=f"phase-{n}"))
    for name,items in vols.items():
        (phases/name).write_text("# UAD phases "+name[:-3]+"\n\n"+"\n\n".join(items)+"\n")
    assert [r["phase"] for r in index]==list(range(7056,10056))
    tab(out/"phase_manifest.tsv",index)
    summary=summarize(h,obs,l,e,f,p)
    (out/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    chart(out,h,p)
    files=sorted(path for path in out.rglob("*") if path.is_file() and path.name!="SHA256SUMS")
    (out/"SHA256SUMS").write_text("".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(out)}\n" for path in files))


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,default=ROOT/"results/ion_routes")
    main(ap.parse_args().out)

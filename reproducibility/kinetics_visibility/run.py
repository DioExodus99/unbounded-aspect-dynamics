"""Rebuild the 1,000 records, their supporting tables and perspective questions."""
import argparse
import csv
import gzip
import hashlib
import io
import math
import statistics
from collections import Counter
from pathlib import Path

import numpy as np
from chemistry import CLOCKS, RATE_SETS, simulate
from visibility import COMMITS, build, forecast


def encode(rows, last=None):
    fields = list(dict.fromkeys(k for row in rows for k in row))
    if last is not None:
        fields.remove(last)
        fields.append(last)
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({k:(format(v,".12g") if isinstance(v,float) else v) for k,v in row.items()})
    return stream.getvalue().encode()


def dual_point(a,b):
    """UAD stereographic display of two dimensionless readings, with exact inverse."""
    norm = 1 + a*a + b*b
    x,y,z = 2*a/norm, 2*b/norm, 1-2/norm
    assert math.isclose(x*x+y*y+z*z,1.,abs_tol=1e-12)
    assert math.isclose(x/(1-z),a,abs_tol=1e-10) and math.isclose(y/(1-z),b,abs_tol=1e-10)
    return dict(dne_a=a,dne_b=b,dne_x=x,dne_y=y,dne_z=z)


def chemistry_summary(rows):
    groups = {"all":rows,"primary":[r for r in rows if r["clock"]=="S_exit" and r["spacing_ns"] in (1,5)]}
    for key in CLOCKS:
        groups[key] = [r for r in rows if r["clock"]==key]
    for spacing in (.2, 1, 5, 20, 100):
        groups[f"spacing_{spacing:g}_ns"] = [r for r in rows if r["spacing_ns"]==spacing]
    summary = []
    for key,cohorts in groups.items():
        item = dict(group=key,cohorts=len(cohorts))
        for method in ("ordinary","sphere"):
            resolved = [r[method+"_fold_error"] for r in cohorts if r[method+"_ns"] is not None]
            item.update({method+"_success":sum(r[method+"_success"] for r in cohorts),
                         method+"_unresolved":len(cohorts)-len(resolved),
                         method+"_median_resolved_fold_error":statistics.median(resolved) if resolved else None})
        item["sphere_only_success"] = sum(r["sphere_success"]>r["ordinary_success"] for r in cohorts)
        item["ordinary_only_success"] = sum(r["ordinary_success"]>r["sphere_success"] for r in cohorts)
        summary.append(item)
    return summary


def behavioral_summary(rows):
    summaries = []
    for study in COMMITS:
        group = [r for r in rows if r["study"]==study]
        for condition in ["all"]+sorted({r["condition"] for r in group}):
            selected = [r for r in group if condition=="all" or r["condition"]==condition]
            usable = [r for r in selected if r["label"] is not None]
            summary = dict(study=study,condition=condition,selected=len(selected),scored=len(usable),
                           seen=sum(r["label"] for r in usable))
            for method in ("baseline","ordinary","sphere"):
                summary[method+"_brier"] = statistics.mean(r[method+"_brier"] for r in usable)
            summaries.append(summary)
    return summaries


def questions(chem, human):
    for r in chem:
        source,clock = r["source"],r["clock"]
        if r["sphere_ns"] is None:
            estimate = "The sphere fit is unresolved at this inspection spacing."
        else:
            estimate = f"The sphere estimates {r['sphere_ns']:.4g} ns against {r['model_mean_ns']:.4g} ns in the generator."
        responses = [
            ("Who","Which entities contribute to this estimate?",f"256 simulated magnesium–sulfate pairs, cohort {r['replicate']}, under the {source} rates."),
            ("What","What event stops this clock?",f"The registered endpoint is {clock}."),
            ("Where","Where does the modeled pair start?",f"Hydration state {clock[0]} in the aqueous four-state model."),
            ("Why","Why is there a reference mean?",f"The {source} transition rates specify it analytically as {r['model_mean_ns']:.5g} ns."),
            ("When","When was survival inspected?",f"The six inspections ran from {r['spacing_ns']:g} to {32*r['spacing_ns']:g} ns."),
            ("How","How did square-root probability geometry estimate duration?",estimate),
            ("If","If a factor of two is allowed, which estimates succeed?",f"Sphere {r['sphere_success']}, ordinary {r['ordinary_success']} (1 means success, unresolved counts as 0).")]
        for key,q,a in responses:
            yield dict(phase=r["phase"],perspective=key,question=q,answer=a)
    for r in human:
        y = r["label"]
        answer = "Unscored, with no eligible recorded report." if y is None else f"The recorded report was {'seen' if y else 'unseen'}."
        responses = [
            ("Who","Whose forecast is held out?",f"Public participant {r['who']:02d}. Only other participants trained the forecast."),
            ("What","What task condition did the event codes assign?",r["condition"]+" (design marker "+str(r["design_code"])+")."),
            ("Where","Where can this trial be checked?",f"{r['study']}, participant {r['who']:02d}, trial identifier {r['trial']}."),
            ("Why","Why is this trial included?", "Its design qualified and its outcome-blind hash rank and participant rotation selected it."),
            ("When","When is the forecast evaluated?",f"At this trial’s reported outcome. {answer}"),
            ("How","How likely was a seen report under the two geometries?",f"Ordinary {r['ordinary']:.5f}, sphere {r['sphere']:.5f}."),
            ("If","If the task condition is hidden, what probability remains?",f"The other-participant baseline is {r['baseline']:.5f}. Event audit: {r['audit']}.")]
        for key,q,a in responses:
            yield dict(phase=r["phase"],perspective=key,question=q,answer=a)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path,help="Directory for the two pinned public OpenNeuro Git clones")
    parser.add_argument("output",type=Path)
    parser.add_argument("--fetch",action="store_true",help="Acquire only development event files in these clones")
    args = parser.parse_args()
    args.source.mkdir(exist_ok=True,parents=True)
    args.output.mkdir(exist_ok=True,parents=True)
    chem = simulate()
    trials,manifest = build(args.source,args.fetch)
    human,audits = forecast(trials)
    chem_stats = chemistry_summary(chem)
    human_stats = behavioral_summary(human)
    phase_rows = []
    for r in chem:
        counts = [int(c) for c in r["survivors"].split(",")]
        phase_rows.append(dict(phase=r["phase"],branch="chemistry",**{k:v for k,v in r.items() if k!="phase"},
                               **dual_point(counts[0]/256,counts[-1]/256)))
    for r in human:
        phase_rows.append(dict(phase=r["phase"],branch="visibility",**{k:v for k,v in r.items() if k!="phase"},
                               **dual_point(r["ordinary"],r["sphere"])))
    assert [r["phase"] for r in phase_rows] == list(range(16159,17159))
    assert len({(r["study"],r["who"],r["trial"]) for r in human}) == 500
    perspective = list(questions(chem,human))
    assert len(perspective) == 7000 and all(n==7 for n in Counter(r["phase"] for r in perspective).values())
    outputs = {"phases.tsv":encode(phase_rows, last="branch"),"questions.tsv.gz":gzip.compress(encode(perspective),mtime=0),
               "chemistry_summary.tsv":encode(chem_stats),"visibility_summary.tsv":encode(human_stats),
               "event_audit.tsv":encode(audits, last="eligible"),"input_files.tsv":encode(manifest)}
    rates = [dict(source=source,**dict(zip(("D_F","D_S","S_D","S_C","C_S"),values)),
                  **{r["clock"]+"_ns":r["model_mean_ns"] for r in chem if r["source"]==source})
             for source,values in RATE_SETS.items()]
    outputs["published_rate_clocks.tsv"] = encode(rates)
    checksums = [hashlib.sha256(data).hexdigest()+"  "+name for name,data in sorted(outputs.items())]
    for name,data in outputs.items():
        (args.output/name).write_bytes(data)
    (args.output/"SHA256SUMS").write_text("\n".join(checksums)+"\n")


if __name__ == "__main__":
    main()

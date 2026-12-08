"""Build phase evidence, readable records, and machine-readable summaries."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from statistics import mean
from collections import defaultdict

import numpy as np

from empirical import empirical
from figure import plot
from records import record
from systems import intervention, regrowth
from tracer import METHODS, controls, simulation

ROOT = Path(__file__).resolve().parents[2]


def norm(x):
    if x is None:
        return ""
    if isinstance(x,(np.floating,float)):
        return format(float(x),".12g")
    return x


def save_rows(path, rows):
    with path.open("w",newline="") as fp:
        w = csv.DictWriter(fp,list(rows[0]),delimiter="\t",lineterminator="\n")
        w.writeheader()
        w.writerows({k:norm(v) for k,v in r.items()} for r in rows)


def averages(rows, keys):
    return {k:mean(float(x[k]) for x in rows) for k in keys}


def summary(head, angles, sim, bounds, design):
    stats = {}
    for study in ("worm","culture"):
        rows = [r for r in head if r["study"]==study]
        keys = ("ordinary_error","sphere_error","vector_error","ordinary_brier","sphere_brier")
        stats[study] = dict(n=len(rows),**averages(rows,keys))
        if study == "culture":
            stats["culture_group_degrees"] = {g:mean(r["angle_deg"] for r in rows if r["group"]==g)
                                               for g in sorted({r["group"] for r in rows})}
    stats["origin_ranges"] = {}
    for g in dict.fromkeys(r["group"] for r in angles):
        rows = [r for r in angles if r["group"]==g]
        stats["origin_ranges"][g] = {k:[float(min(r[k] for r in rows)),float(max(r[k] for r in rows))]
                                      for k in ("ordinary_mae","sphere_mae")}
    stats["max_sphere_vector_gap_degrees"] = max(r["max_vector_gap"] for r in angles)
    keys = (*METHODS,*["fixed_"+x for x in METHODS])
    stats["simulation"] = dict(cases=len(sim),draws=sum(r["trials"] for r in sim),**averages(sim,keys))
    stats["by_depth"] = {n:averages([r for r in sim if r["depth"]==n],METHODS) for n in (4,16,64,256)}
    stats["by_sensitivity"] = {s:averages([r for r in sim if r["sensitivity"]==s],keys) for s in (.15,.50,.90)}
    stats["bound_checks"] = sum(int(r["sphere_lower"]-1e-12<=r["exact_error"]<=r["sphere_upper"]+1e-12) for r in bounds)
    stats["design_exact_within_512"] = sum(r["exact_depth"] is not None for r in design)
    stats["design_certified_within_512"] = sum(r["sphere_depth"] is not None for r in design)
    return stats


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    volumes = out/"phases"
    volumes.mkdir(exist_ok=True)
    head,angles = empirical()
    sim = simulation()
    bounds,design = controls()
    data = dict(headings=head,origins=angles,tracer=sim,bounds=bounds,design=design)
    manifests, chapters = [], defaultdict(list)
    for family,rows in data.items():
        save_rows(out/f"{family}.tsv",rows)
        for r in rows:
            p = r["phase"]
            start = 5555+50*((p-5555)//50)
            volume = f"{start}-{start+49}.md"
            title,result,qs = record(family,r)
            chapters[volume].append(f"## Phase {p}\n\n**{title}**\n\n{result}\n\n"+"\n".join("- "+q for q in qs)+"\n")
            manifests.append(dict(phase=p,table=family+".tsv",volume="phases/"+volume))
    assert [r["phase"] for r in manifests]==list(range(5555,7055))
    for filename,blocks in chapters.items():
        (volumes/filename).write_text(f"# UAD phases {filename[:-3]}\n\n"+"\n".join(blocks))
    save_rows(out/"phase_manifest.tsv",manifests)
    dynamics, cores = regrowth()
    save_rows(out/"regrowth.tsv",dynamics)
    save_rows(out/"cores.tsv",cores)
    save_rows(out/"nested.tsv",intervention())
    (out/"summary.json").write_text(json.dumps(summary(head,angles,sim,bounds,design),indent=2,allow_nan=False)+"\n")
    plot(out/"growth.png",dynamics,sim)
    paths = sorted(p for p in out.rglob("*") if p.is_file() and p.name!="SHA256SUMS")
    (out/"SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(out)}\n" for p in paths))


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=ROOT/"results/growth")
    main(ap.parse_args().out)

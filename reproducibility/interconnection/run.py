"""Run the fixed 500-phase protocol and write reproducible aggregate evidence."""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import cos, pi
from pathlib import Path

import comparison
import figure
import human
import wiring


def enumerate_model(j, directed, intervention=None):
    p = Fraction(j,32)
    joint=[Fraction(0)]*4
    for u,error in product((0,1), repeat=2):
        a = u if intervention is None else intervention
        b = (a if directed else u)^error
        joint[2*a+b] += (p if error else 1-p)/2
    assert sum(joint)==1
    return joint


def ambiguities():
    rows=[]
    for j in range(16):
        data={}
        for name,directed in (("common",False),("channel",True)):
            obs=enumerate_model(j,directed)
            do0=enumerate_model(j,directed,0)
            do1=enumerate_model(j,directed,1)
            data[name]=[[str(v) for v in prob] for prob in (obs,do0,do1)]
        assert data["common"][0]==data["channel"][0]
        rows.append(dict(phase=3935+j,noise=str(Fraction(j,32)),tables=data,
                         observational_tv="0",common_effect="0",channel_effect=str(1-Fraction(j,16))))
    return rows


def identity(rows):
    discrepancies=[]
    roundtrips=[]
    for r in rows:
        x,y=r["effect_ab"],r["effect_ba"]
        pred=1-(1-r["common_bits"]/256)*((1-x)*(1-y)+x*y)/2
        discrepancies.append(abs(r["agreement"]-pred))
        roundtrips.extend(abs((1-cos(r[a]*pi/180))/2-r[e]) for a,e in
                          (("ab_angle","effect_ab"),("ba_angle","effect_ba")))
    assert max(roundtrips)<1e-14
    return dict(worst_angle_inverse_error=max(roundtrips),max_observed_agreement_minus_expectation_abs=max(discrepancies))


def tsv(path, rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k:"NA" if v is None else v for k,v in r.items()})


def write_records(out,notes,blocks,wire,ambiguity,closing):
    raw=[]
    for family,items in (("human",blocks),("wiring",wire),("ambiguity",ambiguity),("summary",closing)):
        for item in items:
            raw.append(dict(family=family,**item))
    assert [r["phase"] for r in raw]==list(range(3455,3955))
    notes.mkdir(parents=True,exist_ok=True)
    manifest=[]
    with (out/"phase_records.jsonl").open("w") as f:
        for r in raw:
            f.write(json.dumps(r,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n")
    titles=["Do the two angle equations agree with the bit experiment?",
            "Can agreement or intervention identify an effective connection?",
            "Did partners use confidence more similarly?",
            "Which interpretations of shared consciousness can these tests distinguish?"]
    for first in range(0,len(raw),50):
        batch=raw[first:first+50]
        filename=f"phases_{batch[0]['phase']}_{batch[-1]['phase']}.md"
        lines=[f"# Phases {batch[0]['phase']}–{batch[-1]['phase']}","",
               "[Research report](../INTERCONNECTED_PERSPECTIVES_3455_3954.md) · [All numerical records](../../results/interconnection/phase_records.jsonl)",""]
        for r in batch:
            n=r["phase"]
            if r["family"]=="human":
                title=f"{r['task'].title()} task · pair {r['pair']}, block {r['block']}"
                result=(f"The private choices agreed on {r['agreement']:.1%} of 40 trials. The angle between the partners’ confidence histograms "
                        f"was {r['angle_deg']:.2f}°, compared with {r['isolated_angle_deg']:.2f}° for this pairing in isolation.")
                if r["flat_brier"] is not None:
                    result += f" Forward Brier scores were {r['flat_brier']:.5f} for arithmetic pooling and {r['sphere_brier']:.5f} for spherical pooling."
            elif r["family"]=="wiring":
                title=f"Seed {r['seed_block']} · {r['common_bits']} shared bits, {r['wiring']}, width {r['width']}"
                result=(f"Across 256 worlds the outputs agreed on {r['agreement']:.3%} of their bits. Changing A altered "
                        f"{r['effect_ab']:.2%} of B’s bits. Changing B altered {r['effect_ba']:.2%} of A’s bits.")
            elif r["family"]=="ambiguity":
                title=f"Common input and direct communication at noise {r['noise']}"
                result=(f"The two models give identical joint observations. Setting A high versus low changes B’s probability "
                        f"of being high by 0 in the common-input model and {r['channel_effect']} in the channel model.")
            else:
                title=titles[n-3951]
                result=r["finding"]
            manifest.append(dict(phase=n,family=r["family"],title=title,path=f"notes/interconnection/{filename}#phase-{n}"))
            lines.extend([f"## Phase {n}","",f"**{title}**","",result,""])
        (notes/filename).write_text("\n".join(lines))
    tsv(out/"phase_manifest.tsv",manifest)


def run(source,out,notes):
    out.mkdir(parents=True,exist_ok=True)
    blocks,pairs,human_summary=human.run(source)
    forecasts,math_summary=comparison.compare_people(blocks,pairs,source)
    wire=wiring.run()
    same_rules=comparison.compare_wiring(wire)
    ambiguous=ambiguities()
    for row in ambiguous:
        row["observational_sphere_angle_deg"]=0.0 if row["tables"]["common"][0]==row["tables"]["channel"][0] else None
    geometry={**identity(wire),**same_rules}
    detection=wiring.classify(wire)
    summary=dict(human=human_summary,detectors=detection,geometry=geometry,standard_and_sphere=math_summary,
                 paired_human_trials=3840,distinct_simulated_worlds=2048,bit_pair_comparisons=384*256*256)
    closing=[
        dict(phase=3951,finding="Across both directions the signed-vector angle recovered the intervention size to floating-point precision.",**geometry),
        dict(phase=3952,finding=f"The agreement rule had {detection['agreement']['fp']} false positives and {detection['agreement']['fn']} false negatives. "
             "In this noiseless designed experiment the intervention rule recovered the effective wiring.",**detection),
        dict(phase=3953,finding=f"The mean full-session confidence angle changed by {human_summary['social']['angle_delta']:.2f}° in the social task "
             f"and {human_summary['observe']['angle_delta']:.2f}° in the observe task, relative to each pairing’s isolated baseline.",forecast_and_distance=math_summary,**human_summary),
        dict(phase=3954,finding="Shared input, directed influence and the existence of one shared subject are distinct claims. The first two can give identical observed responses. "
             "These data contain no independent measure of a shared subject of experience.",phenomenal_subject_count="unidentified")]
    tsv(out/"human_blocks.tsv",blocks)
    tsv(out/"human_pairs.tsv",pairs)
    tsv(out/"forward_forecasts.tsv",forecasts)
    tsv(out/"wiring.tsv",wire)
    (out/"summary.json").write_text(json.dumps(summary,sort_keys=True,indent=2)+"\n")
    write_records(out,notes,blocks,wire,ambiguous,closing)
    figure.draw(out)
    files=sorted([*out.glob("*.tsv"),out/"phase_records.jsonl",out/"summary.json",out/"shared_input_and_influence.png"])
    (out/"SHA256SUMS").write_text("".join(sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n" for p in files))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","out","notes"):
        p.add_argument(k,type=Path)
    config=p.parse_args()
    run(config.source,config.out,config.notes)

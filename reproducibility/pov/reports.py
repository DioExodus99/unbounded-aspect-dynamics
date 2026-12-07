"""Generate individually linked results in compact groups of 25 phase records."""
import argparse
import json
from pathlib import Path

import pandas as pd

from scenes import write_tsv


def publish_reports(output):
    dest=output/"notes/pov"
    dest.mkdir(parents=True,exist_ok=True)
    results=output/"results/pov"
    def table(name):
        return pd.read_csv(results/(name+".tsv"),sep="\t")
    code=json.loads((results/"code_summary.json").read_text())
    modules=[]
    body=[]
    for idx,r in enumerate(table("ownership").itertuples(),1):
        text=(f"Synchrony changed the touch-location rating by **{r.delta_touch:+d}** and the ownership rating by "
              f"**{r.delta_owner:+d}** points (−3 to +3). Their normalized DNE points were {r.separation_deg:.2f}° apart. "
              f"The endpoint missed the circle preserving ownership minus touch by **{r.diagonal_deg:.2f}°**, "
              f"and the one preserving ownership alone by {r.fixed_b_deg:.2f}°. A shared shift learned from other "
              f"instruction groups gave {r.shared_error:.2f} rating points RMSE here, versus {r.touch_only_error:.2f} for touch alone.")
        body.append((r.phase,f"Ownership record {idx}",text))
    modules.append(("Bodily ownership",body,"ownership"))
    for study,title in (("zhang","Zhang and Wamsley"),("oudiette","Oudiette/Lacaux")):
        batch=[]
        for idx,r in enumerate(table("awakenings").query("family==@study").itertuples(),1):
            if r.scored:
                outcome=(f"Two-reading probability errors on the source-coded report were {r.baseline_loss:.5f} "
                         f"for stage and eye power, {r.additive_loss:.5f} with added scalp powers and "
                         f"{r.joint_loss:.5f} with their products.")
            else:
                outcome="The original interview outcome is missing. Both forecasts are retained; this record contributes no prediction error."
            text=(f"The model trained on other people in this cohort forecast **({r.joint_any:.3f}, {r.joint_detail:.3f})** "
                  f"for an affirmative report and a detailed report. The gap {r.forecast_gap:.3f} is its probability "
                  f"of affirmation without content recall. Training in the other study instead gave "
                  f"({r.external_any:.3f}, {r.external_detail:.3f}), a {r.model_separation_deg:.2f}° separation on the DNE sphere. {outcome}")
            batch.append((r.phase,f"{title} awakening {idx}",text))
        modules.append((title+" awakening forecasts",batch,"awakenings"))
    att=[]
    for r in table("attention").itertuples():
        window="all past positions" if r.window==0 else "only current and immediately previous positions"
        text=(f"Query {r.cue}, strength {r.strength}, {r.key_relation} keys. A and B were {r.lag_A} and {r.lag_B} positions "
              f"before the query, with {window} visible. In the released OpenAI function, unit value changes at A and B "
              f"caused output changes **({r.sensitivity_A:.5f}, {r.sensitivity_B:.5f})**. Their sphere point was "
              f"({r.X:.4f}, {r.Y:.4f}, {r.Z:.4f}). Changing the future value produced {r.future:.1f}. "
              f"The largest discrepancy from the independent exponential-weight calculation was {r.analytic_error:.2g}.")
        att.append((r.phase,f"Attention case {r.phase-2361}",text))
    modules.append(("Interventions in reference attention",att,"attention"))
    sp=[]
    for r in table("spatial").itertuples():
        text=(f"In scene {r.scene}, the requested observer was **{r.observer}**. The assistant gave **{r.assistant}** "
              f"(side, fore/aft); the geometry key was **{r.key}**. Side and fore/aft correctness placed the response "
              f"at ({r.X:.3f}, {r.Y:.3f}, {r.Z:.3f}) on the sphere. Using A for every request gave {r.always_A}; "
              f"using north for the named observer's heading gave {r.north_default}. Both A and B answers used the same world scene.")
        sp.append((r.phase,f"Perspective scene {r.scene}, observer {r.observer}",text))
    modules.append(("Current assistant's viewpoint judgments",sp,"spatial"))
    counts=table("sleep_counts")
    n=int(counts.episodes.sum()-counts.missing.sum())
    pos=int(counts.detail.sum()+counts.without_detail.sum())
    s=code["spatial"]
    ctrl=[
        (2450,"Which differences define circles?",r"For $ua+vb=k$ with $(u,v)\ne(0,0)$, substitution of the chart gives $uX+vY+kZ=k$. "
         r"The plane meets the unit sphere in a circle. Its radius is $\sqrt{u^2+v^2}/\sqrt{u^2+v^2+k^2}$. The north pole is omitted. "
         r"Human ratings impose a square domain; nested report probabilities impose $0\le b\le a\le1$, where only $0\le a-b\le1$ is possible. "
         f"On signed and boundary test readings, the maximum identity residual was {max(code['controls'].values()):.2g}. The equations remain defined for a proposed relation with no admissible observed pair."),
        (2451,"Can a negative report identify absence?",f"Among {n} valid awakenings, {pos} affirmed experience with or without detail. "
         f"Assuming all positive reports are accurate about the target period, two assignments fit the records: all negative reports reflect absence, "
         f"or all negative reports reflect forgotten experiences. These give **{pos/n:.2%} to 100%** for the experience fraction among these scored episodes. "
         f"Including the {int(counts.missing.sum())} missing outcomes with no extra assumptions gives {pos/counts.episodes.sum():.2%} to 100% among all episodes. "
         "These are assumption-dependent identification bounds, not confidence intervals; allowing both false positives and false negatives without restrictions removes even the lower bound."),
        (2452,"Does the selected spatial origin matter?",f"The current assistant and the full coordinate transform each gave both components correctly on {s['recorded']['assistant']['joint']}/24. "
         f"Always using A's position and heading yielded {s['recorded']['always_A']['joint']}/24. Replacing each named heading with north yielded {s['recorded']['north_default']['joint']}/24. "
         "Each ablation changes the reference program, not the model answering the original prompts. The frame can be necessary for this calculation even when the program has no persistent self representation."),
        (2453,"Can a memorized answer imitate viewpoint use?",f"A table populated with the assistant's saved answers reproduced all 24 familiar responses. "
         f"On {s['new_rows']} unlisted queries, that table abstained {s['new_lookup_abstentions']} times and the transform scored {s['new_transform_correct']} correct. "
         "Only those two programs were run on the new queries. Agreement on familiar inputs leaves their mechanisms underdetermined; generalization distinguishes these particular implementations."),
        (2454,"What generates a point of view?", "A choice of origin and axes sufficed for the scored spatial task. Timed touch changed two aspects of reported bodily perspective. "
         "Human EEG power products showed no consistent improvement in forecasting affirmative experience and recalled detail across the two cohorts. "
         "The paired readings discriminate these functional and report-based hypotheses. A rule necessary and sufficient for the existence of an experiencing subject remains unidentified. "
         "[Evidence and full comparisons](../POINT_OF_VIEW_1455_2454.md)."),
    ]
    modules.append(("Identification and causal controls",ctrl,"code_summary"))
    manifest=[]
    for family,records,source in modules:
        for i in range(0,len(records),25):
            block=records[i:i+25]
            first,last=block[0][0],block[-1][0]
            filename=f"phases_{first}_{last}.md"
            result_file=source+(".json" if source=="code_summary" else ".tsv")
            chunks=[f"# {family} · Phases {first}–{last}\n\n[Series interpretation](../POINT_OF_VIEW_1455_2454.md) · "
                    f"[Numerical records](../../results/pov/{result_file}) · [Protocol](../../reproducibility/pov/PROTOCOL.md)\n"]
            for n,title,text in block:
                chunks.append(f"## Phase {n}\n\n**{title}** · {text}\n")
                manifest.append(dict(phase=int(n),evidence=family,title=title,report=f"notes/pov/{filename}#phase-{n}"))
            (dest/filename).write_text("\n".join(chunks))
    assert [r["phase"] for r in manifest]==list(range(1455,2455))
    write_tsv(results/"phase_manifest.tsv",manifest)
    entries=[f"| {r['phase']} | [{r['title']}]({r['report']}) |" for r in manifest]
    index=output/"PHASE_INDEX.md"
    if index.exists():
        # Idempotent for the current series; preserve later additions if present.
        original=index.read_text().splitlines()
        numbers={int(parts[1].strip()) for l in original if len(parts:=l.split("|"))>2 and parts[1].strip().isdigit()}
        if numbers.isdisjoint(range(1455,2455)):
            index.write_text("\n".join(original+entries)+"\n")
        elif not set(range(1455,2455)).issubset(numbers):
            raise ValueError("Index already contains a partial series")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    publish_reports(parser.parse_args().output)

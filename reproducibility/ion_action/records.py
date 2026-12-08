"""Compile an individually addressable review and seven questions for each phase."""
import argparse
from hashlib import sha256
from pathlib import Path

import pandas as pd

from human import save
from reviews import TOPICS,LENSES

WORDS=("Who","What","Where","Why","When","How","If")


def entries(out):
    def table(name):
        return pd.read_csv(out/(name+".tsv"),sep="\t")
    predictions=table("forecasts").query("endpoint=='detail'").pivot(index="phase",columns="model",values="p")
    for r in table("eeg_inputs").itertuples():
        n=r.phase; model=predictions.loc[n]
        observed="missing" if pd.isna(r.report) else ("negative","affirmative without detail","recalled detail")[int(r.report)]
        title=f"{r.study.title()} awakening {n-(3954 if r.study=='zhang' else 4262)}"
        yield n,"human",title,(
            f"The recorded response was {observed}. The ordered ordinary and sphere models assigned {model.flat_signed:.4f} "
            f"and {model.sphere_signed:.4f} probability to remembered content, respectively."),[
            f"Who supplied this outcome in the {r.study.title()} cohort?",
            f"What did the participant report after awakening in phase {n}?",
            "Where do O1, C3 and the eye channel enter the forecast?",
            "Why might stage, eye movement or recall account for a change in the predicted report?",
            "When did the early and late windows occur relative to waking?",
            "How do ordered and unordered trajectories compare when the other study supplies the training data?",
            "If the report is missing or lacks recalled detail, which conclusions remain possible?"]
    for r in table("membrane").query("dt==0.01").itertuples():
        title=f"{r.graph} network · {r.profile} potassium, +{r.mean_K_mM:g} mM mean, coupling {r.coupling:g}, interval {r.gap} ms"
        yield r.phase,"network",title,(
            f"At source/receiver the pulsed run had {r.spikes0}/{r.spikes7} spikes, and sham had {r.sham0}/{r.sham7}. "
            f"The receiver's maximum pulse–sham voltage difference was {r.peak_mV7:.4g} mV."),[
            "Who supplies the input and which modeled site receives it?",
            f"What downstream change follows two equal-charge pulses spaced {r.gap} ms apart?",
            f"Where does the {r.profile} potassium profile sit on the {r.graph} graph?",
            "Why could a spontaneous spike or an electrical load give a misleading count?",
            "When did the receiver first cross threshold compared with the sham?",
            f"How does coupling {r.coupling:g} change the effect of an input confined to site zero?",
            "If the integrator step is halved, do the spike counts remain the same?"]
    for r in table("transport").itertuples():
        title=f"{r.direction.title()} transport · {r.hops} hops, {r.delay} ticks per link, {r.pattern} input"
        yield r.phase,"transport",title,(
            f"The models produced {r.activity_events} matching site–time events. The first arrival was at tick {r.first_arrival}. "
            f"Of {r.arrivals} arrivals, {r.carrier_source_labels} carried source identity in transport and {r.relay_source_labels} in the relay."),[
            "Who supplies the label on the last responding site?",
            f"What distinguishes parent material from a local response to the {r.pattern} pattern?",
            f"Where do the two mechanisms diverge on this {r.hops}-hop chain?",
            "Why can identical activity traces conceal completely different material paths?",
            f"When should the final site respond at a delay of {r.delay} ticks per hop?",
            f"How does cutting the middle link alter transmission in the {r.direction} direction?",
            "If both activity traces vanish after the cut, which label measurement can separate them?"]
    for i,(topic,source,qs,answers) in enumerate(TOPICS):
        for j,(lens,answer) in enumerate(zip(LENSES,answers)):
            yield 5405+i*5+j,"review",f"{topic} · {lens}",answer+f" [Source]({source})",qs
    for r in table("clusters").itertuples():
        title=f"{r.composition} group · half-width {r.halfwidth_nm:g} nm, background {r.background_mM} mM"
        yield r.phase,"cluster",title,(
            f"The two probe signals were {r.left:.5g} and {r.right:.5g} in reduced units. Ideal free pair separation squared grew "
            f"by {r.free_pair_growth_nm2:.3f} nm² at 1 ns. The distance test flagged {r.free_flagged}/512 free and {r.rigid_flagged}/512 rigid pairs. "
            f"[Parent and daughter outcomes for {r.composition} and four inventory sizes](../../results/ion_action/parent_daughter.tsv)."),[
            f"Who supplies a daughter's {r.composition} ions in the fragmentation, mixed and recruitment explanations?",
            f"What local signal remains given total charge {r.charge_e} elementary charges?",
            f"Where are the probes relative to this {r.halfwidth_nm:g} nm half-width group?",
            "Why could several daughter groups appear when no parent material reaches them?",
            "When would pair separation, source labels or a delayed local response become detectable?",
            f"How do a {r.background_mM} mM screening background, species mobility and ordinary versus angular readout change interpretation?",
            "If the parent event is suppressed or only its material is intercepted, what reaches the grandchildren?"]


def run(out,notes):
    notes.mkdir(parents=True,exist_ok=True)
    rows=list(entries(out))
    assert [r[0] for r in rows]==list(range(3955,5555))
    manifest=[]
    for k in range(0,len(rows),50):
        batch=rows[k:k+50]
        filename=f"phases_{batch[0][0]}_{batch[-1][0]}.md"
        lines=[f"# Phases {batch[0][0]}–{batch[-1][0]}","",
               "[Research report](../IONS_ACTION_3955_5554.md) · [Methods and data](../../reproducibility/ion_action/README.md)",""]
        for phase,family,title,result,questions in batch:
            assert len(questions)==7 and all(q.startswith(w+" ") and q.endswith("?") for w,q in zip(WORDS,questions))
            manifest.append(dict(phase=phase,family=family,title=title,path=f"notes/ion_action/{filename}#phase-{phase}"))
            lines.extend([f"## Phase {phase}","",f"**{title}**","",result,"",*["- "+q for q in questions],""])
        (notes/filename).write_text("\n".join(lines))
    save(pd.DataFrame(manifest),out/"phase_manifest.tsv")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path);p.add_argument("notes",type=Path)
    args=p.parse_args();run(args.out,args.notes)

"""Rebuild the four phase tables, their summaries, and the seven questions for each record."""
import argparse
import csv
import gzip
import io
from pathlib import Path

from rotary import inventory, early_comparisons, angle_comparisons, checkpoints
from shared import ROOT, tsv, workbook
from structures import structural


def perspectives(rows, batch):
    for r in rows:
        if batch=="early":
            identity=f"run {r['run']}, prefix {r['prefix_ns']} ns, {r['outcome']}"
            questions=(f"Who supplies the trajectory in {identity}?",f"What is the observed end-of-run {r['outcome']} label?",
                       "Where is the reporter on the rotating pump?", "Why could exposure duration affect the label?",
                       f"When does the {r['prefix_ns']} ns information cutoff occur relative to the endpoint?",
                       "How do DNE, ordinary angular features and training prevalence compare?",
                       "If follow-up is held fixed, do the method comparisons persist?")
        elif batch=="bins":
            identity=f"run {r['run']}, angular bin {r['bin']}, {r['outcome']}"
            questions=(f"Who contributes exposure for {identity}?",f"What probability is assigned to bin {r['bin']}?",
                       "Where does this bin lie on the motor-angle scale?", "Why account for time spent in the bin?",
                       "When in the observed track were these exposures sampled?",
                       "How does the spherical midpoint compare with ordinary pooling and exposure weighting?",
                       "If no event was recorded, which parts of this record remain observable?")
        elif batch=="tracks":
            identity=f"run {r['run']}, {r['ion']} sodium, {r['time_ns']} ns"
            questions=(f"Who is tracked at {identity}?", "What physical endpoint belongs to this ion role?",
                       "Where is the target environment relative to the protein site?",
                       "Why distinguish site dissociation from exit into the periplasm?",
                       f"When does the 50 ns future interval end after time {r['time_ns']} ns?",
                       "How do ordinary occupancy, elapsed time and the two UAD readings score?",
                       "If the event already occurred, should this checkpoint enter the forecast score?")
        else:
            identity=f"{r['pdb']}, chain A, {r['residue']}{r['resid']}{r['insertion']}"
            questions=(f"Who defines the reference for {identity}?", "What are the radial and width changes?",
                       f"Where is this residue among the 200 neutral-dark distance ranks?",
                       "Why can proportional geometry and absolute triangle size respond differently?",
                       f"When was the {r['stage']} structure sampled?", "How does DNE compare with the raw radial displacement?",
                       "If a change also appears in the acidic dark control, what interpretation remains possible?")
        if batch=="early":
            answers=(f"Held-out rotary simulation {r['run']}, fold {r['fold']}.",
                     f"Observed endpoint {r['observed']} (0 means unobserved during follow-up).",
                     "Motor-ring orientation relative to the study reference.",
                     f"The recorded track ends at {r['followup_ns']} ns; other durations differ.",
                     f"Cutoff {r['prefix_ns']} ns; most individual event times are unavailable.",
                     f"Probability: DNE {r['dne']:.4f}, ordinary {r['standard']:.4f}, prevalence {r['prevalence']:.4f}.",
                     "The 500 ns subset is separately scored in early_scores.tsv; it has 31 runs.")
        elif batch=="bins":
            intervals=("<10","10 to <20","20 to <30","30 to <40","40 or more")
            answers=(f"Simulation {r['run']} contributes the held-out exposure.",
                     f"Probability: occupancy {r['occupancy']:.4f}, density {r['density']:.4f}.",
                     f"{intervals[r['bin']]} degrees.", "A frequently visited angle has more opportunity for an event.",
                     f"{r['exposure_frames']} one-nanosecond samples fall in this bin.",
                     f"Spherical midpoint {r['sphere_mid']:.4f}; arithmetic midpoint {r['arithmetic_mid']:.4f}.",
                     "Exposure and predictions exist; an event-location score requires an observed event.")
        elif batch=="tracks":
            answers=(f"The {r['ion']} ion in run {r['run']}.",
                     "First binding to site II." if r['ion']=="incoming" else "Release into the periplasm.",
                     "Protein oxygen contacts." if r['ion']=="incoming" else "Water oxygen contacts.",
                     "Site III dissociation precedes periplasmic exit in both detailed runs.",
                     f"Window ends at {r['time_ns']+50} ns; reported endpoint {r['endpoint_ns']} ns.",
                     (f"Forecasts: DNE {r['dne']:.4f}, fraction {r['fraction']:.4f}, time {r['elapsed']:.4f}; outcome {r['event_within_50ns']}."
                      if r['at_risk'] else "Post-event checkpoint, outside fit and score."),
                     "Only checkpoints strictly before the first event enter the risk set.")
        else:
            answers=("Neutral dark reference 6TK6; chain A atoms retained across all models.",
                     f"Radial RMS {r['radial_rms_A']:.4f} Å, width RMS {r['width_rms_A']:.4f} Å.",
                     f"Rank {r['dark_rank']}/200, dark distance to retinal C10 {r['dark_C10_A']:.3f} Å.",
                     "Normalization drops common scale; semiperimeters include length and landmark separation.",
                     r['stage'], f"DNE [{r['sphere_angle_rad']:.5f} rad | {r['width_rms_A']:.4f} Å in 1 Å units].",
                     "Environment or model differences may also contribute to a similar reading.")
        yield (r["phase"],batch,identity,*questions,*answers)


def main(wb_path,pdb_dir,out):
    wb=workbook(wb_path)
    paths,events=inventory(wb)
    early,early_scores=early_comparisons(paths,events)
    bins,bin_scores=angle_comparisons(paths,events)
    tracks,track_scores=checkpoints(wb)
    structures,controls,structure_scores=structural(pdb_dir)
    groups={"early":early,"bins":bins,"tracks":tracks,"structures":structures}
    ids=[r["phase"] for group in groups.values() for r in group]
    if ids!=list(range(10059,13059)):
        raise ValueError("Missing, repeated or misordered phase ID")
    out.mkdir(parents=True,exist_ok=True)
    for name,data in {**groups,"early_scores":early_scores,"event_scores":bin_scores,"track_scores":track_scores,
                      "structure_scores":structure_scores,"dark_controls":controls}.items():
        tsv(out/(name+".tsv"),data)
    with (out/"seven_questions.tsv.gz").open("wb") as raw, gzip.GzipFile(filename="",mode="wb",fileobj=raw,mtime=0) as gz:
        with io.TextIOWrapper(gz,encoding="utf-8",newline="") as txt:
            writer=csv.writer(txt,delimiter="\t",lineterminator="\n")
            writer.writerow(["phase","table","case","who","what","where","why","when","how","if", *[k+"_answer" for k in ("who","what","where","why","when","how","if")]])
            for name,data in groups.items(): writer.writerows(perspectives(data,name))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook",type=Path)
    parser.add_argument("--pdb-dir",type=Path,help="Local folder of uncompressed 6TK1–6TK7 PDBs")
    parser.add_argument("--out",type=Path,default=ROOT/"results"/"pump_series")
    args=parser.parse_args()
    main(args.workbook,args.pdb_dir,args.out)

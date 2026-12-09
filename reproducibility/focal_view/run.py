"""Generate all 1,000 indexed forecasts and supporting tests for focal viewpoints."""
import argparse
from collections import Counter
import hashlib
from pathlib import Path

from common import interval,save,score
import ions
import human


def summary(branch,scope,rows,methods):
    out=[]
    for m in methods:
        eligible=[r for r in rows if r.get(m) is not None]
        if eligible:
            out.append(dict(branch=branch,scope=scope,method=m,n=len(eligible),
                            positives=sum(r["y"] for r in eligible),brier=score(eligible,m)))
    return out


def questions(ion,people):
    answers=[]
    for r in ion+people:
        if r["branch"]=="ion":
            qa=[
                ("Who","Whose surroundings define this reading?",f"Sodium {r['who']}, tracking chloride {r['chloride']}."),
                ("What","What future encounter is being tested?",f"Contact within 3.48 Å at either of the next two snapshots. Observed {r['y']}."),
                ("Where","Where is the nearest chloride from this ion?",f"At a periodic distance of {r['distance']:.3f} Å."),
                ("Why","Why was this view eligible?",f"Every chloride was outside direct-contact range at frame {r['index']}."),
                ("When","When did the focal ion last have a chance to encounter this partner?",f"In the previous three snapshots {r['prior_contacts']} were in contact."),
                ("How","How did the wider neighborhood appear on the sphere?",f"The nearest two chloride directions differed by {r['angle']*180:.2f}°. Their distance gap was {r['gap']:.3f} Å."),
                ("If","If only whole-box information were available, what was the forecast?",f"Contact probability {r['box']:.4f}."),
                ("Can","Can measured partner history improve the probability error on this case?",f"Motion-only {r['motion']:.4f}, including history {r['history']:.4f}, observed {r['y']}.")]
        else:
            qa=[
                ("Who","Whose report supplied this outcome?",f"Participant {r['who']:02d}."),
                ("What","What was explicitly reported?",f"The recorded binary report was {'seen' if r['y'] else 'unseen'}."),
                ("Where","Where did the cue point?",f"The cue pointed {'right' if r['right'] else 'left'} in the informative-cue task."),
                ("Why","Why was this trial eligible?",f"It had one recognized design event (code {r['code']}) and an explicit binary report."),
                ("When","When was this person's own calibration learned?",f"Only during trials 1–200. This is later trial {r['index']}."),
                ("How","How did the participant-specific sphere forecast compare?",f"Own {r['own_sphere']:.4f}, peers alone {r['peer']:.4f}."),
                ("If","If another person's past reports were substituted, what would happen?",f"Participant {r['donor']:02d}'s calibration gives {r['wrong_sphere']:.4f}."),
                ("Can","Can this report establish a specific ionic contribution?", "The person reported visibility. Ion identity and ionic currents were unmeasured in this event table.")]
        answers.extend(dict(phase=r["phase"],perspective=w,question=q,answer=a) for w,q,a in qa)
    return answers


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("coordinates","bids_repo","out"):
        parser.add_argument(name,type=Path)
    parser.add_argument("--checkout",action="store_true",help="Check out the 23 development event sheets at their pinned revision")
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    ion,ion_pool,audit=ions.analyse(args.coordinates)
    humans,human_pool,coverage,files,matches=human.analyse(args.bids_repo,args.checkout)
    magn,magn_pool,*_=human.analyse(args.bids_repo,magnitude=True)
    assert [(r["who"],r["index"],r["y"]) for r in humans]==[(r["who"],r["index"],r["y"]) for r in magn]
    for i,r in enumerate(ion+humans,18168):
        r["phase"]=i
        r["branch"]="ion" if i<18668 else "human"
    phase_rows=[dict(phase=r["phase"],**{k:v for k,v in r.items() if k not in ("phase","branch")},branch=r["branch"])
                for r in ion+humans]
    # Branch is always populated and is placed last across the union of both schemas.
    fields=list(dict.fromkeys(k for row in phase_rows for k in row if k!="branch"))+["branch"]
    phase_rows=[{k:r.get(k) for k in fields} for r in phase_rows]
    im=["frequency",*ions.MODELS]
    hm=["peer","own_ordinary","own_sphere","wrong_ordinary","wrong_sphere"]
    scores=[]
    for scope,subset in (("primary",ion),("all_late",ion_pool),("recent_contact",[r for r in ion if r["prior_contacts"]]),
                         ("no_recent_contact",[r for r in ion if not r["prior_contacts"]])):
        scores+=summary("ion",scope,subset,im)
    for scope,basic,control in (("same_frame_donor","wide_sphere","wrong_ion"),
                                ("matched_history_donor","history","wrong_history")):
        scores+=summary("ion",scope,[r for r in ion if r[control] is not None],[basic,control])
    for scope,subset in (("primary",humans),("all_late",human_pool),("targets",[r for r in humans if r["present"]]),
                         ("catch",[r for r in humans if not r["present"]]),
                         ("signed_input_check_magnitude",magn),("all_late_magnitude",magn_pool)):
        scores+=summary("human",scope,subset,hm)
    for who in sorted({r["who"] for r in humans}):
        scores+=summary("human",f"participant_{who:02d}",[r for r in humans if r["who"]==who],hm)
    ci=[]
    for m,ref in (("wide_sphere","box"),("history","motion"),("history","present_only")):
        ci.append(dict(branch="ion",**interval(ion,m,ref,lambda r:min(7,(r["index"]-124)*8//75))))
    ci.append(dict(branch="human",**interval(humans,"own_sphere","peer",lambda r:r["who"])))
    counts=[]
    for scope,subset in (("all",ion),("recent_contact",[r for r in ion if r["prior_contacts"]]),
                          ("no_recent_contact",[r for r in ion if not r["prior_contacts"]])):
        counts.append(dict(scope=scope,cases=len(subset),target_contact=sum(r["y"] for r in subset),
                           any_contact=sum(r["any_contact"] for r in subset)))
    pairs=[]
    for rule in ("exact","within_0.0001"):
        rows=[r for r in matches if r["rule"]==rule]
        pairs.append(dict(rule=rule,pairs=len(rows),different_reports=sum(r["differ"] for r in rows),
                          people=len({r["who"] for r in rows})))
    outputs={"phases.tsv":phase_rows,"scores.tsv":scores,"paired_intervals.tsv":ci,
             "contact_counts.tsv":counts,"geometry.tsv":[audit],"report_coverage.tsv":coverage,
             "public_inputs.tsv":files,"matched_stimuli.tsv":matches,"match_summary.tsv":pairs,
             "questions.tsv.gz":questions(ion,humans)}
    assert len(outputs["questions.tsv.gz"])==8000
    for filename,rows in outputs.items():
        save(args.out/filename,rows)
    manifest="".join(f"{hashlib.sha256((args.out/n).read_bytes()).hexdigest()}  {n}\n" for n in sorted(outputs))
    (args.out/"SHA256SUMS").write_text(manifest)


if __name__=="__main__":
    main()

"""Construct participant-level DNE coordinates from the two human behavioral studies."""
import numpy as np
import pandas as pd

from records import PEOPLE

WORD="https://doi.org/10.1371/journal.pone.0292438"
GABOR="https://doi.org/10.1038/s41598-025-92490-y"


def proportion(values):
    return float(values.mean()) if len(values) else None


def write_groups(out, phase, family, comparison, unit, left, right, l_name, r_name, l_data, r_data, extra, src):
    n_left,n_right=len(l_data),len(r_data)
    if left is None or right is None:
        extra += " At least one required cell was empty. The missing reading was kept open."
    out.append(dict(phase=phase,family=family,comparison=comparison,case=unit,
                    left_label=l_name,right_label=r_name,left=left,right=right,
                    n_left=n_left,n_right=n_right,unit="fraction",detail=extra,source=src))


def overlap(a,b,keys):
    counts=[frame.groupby(keys).correct.agg(["size","sum"]).add_suffix(suffix) for frame,suffix in ((a,"_a"),(b,"_b"))]
    both=counts[0].join(counts[1],how="inner")
    if not len(both):
        return None,None,"No physical setting contained both conditions."
    weights=both[["size_a","size_b"]].min(axis=1)
    x=np.average(both.sum_a/both.size_a,weights=weights)
    y=np.average(both.sum_b/both.size_b,weights=weights)
    return float(x),float(y),(f"{len(both)} shared setting(s) contained {int(both.size_a.sum())} and {int(both.size_b.sum())} eligible trials. "
                             f"The sum of the smaller cell counts was {int(weights.sum())}. The full source-condition counts are given below.")


def words(frame):
    out=[]
    for i,(person,d) in enumerate(frame.groupby("person",sort=True)):
        a=d[d.task=="a"]; c=d[d.task=="c"]
        a2=a[a.pas==2]; c2=c[c.pas==2]; c3=c[c.pas>=3]
        case=f"observer {person:02d}"
        f="masked words"
        write_groups(out,653+i,f,"During a glimpse, can this observer locate a word and distinguish its case?",case,
                     proportion(a2.correct),proportion(c2.correct),"word interval correct","uppercase interval correct",a2,c2,
                     "Both coordinates condition on a glimpse without identifiable detail. Detection and letter-case judgments came from separate blocks.",WORD)
        x,y,detail=overlap(a2,c2,["contrast","soa"])
        write_groups(out,673+i,f,"Does the glimpse difference persist at common contrast and delay?",case,
                     x,y,"word interval correct","uppercase interval correct",a2,c2,detail,WORD)
        x,y,detail=overlap(c3,c2,["contrast","soa"])
        write_groups(out,693+i,f,"At fixed settings, does more reported detail accompany better case judgments?",case,
                     x,y,"case correct with detail","case correct with glimpse",c3,c2,detail,WORD)
        for offset,task,name in ((713,a,"word detection"),(733,c,"letter-case discrimination")):
            yes=task[task.correct==1]; no=task[task.correct==0]
            write_groups(out,offset+i,f,f"How often did this observer report a glimpse on correct and incorrect {name} trials?",case,
                         proportion(yes.pas==2),proportion(no.pas==2),"glimpse among correct","glimpse among incorrect",yes,no,
                         "This reverses the conditioning. It counts glimpse reports among correct and incorrect responses over all recorded settings.",WORD)
    return out


def gabors(frame):
    out=[]
    for i,person in enumerate(PEOPLE):
        d=frame[frame.person==person]
        present=d[d.present]; absent=d[~d.present]
        s=present[present.seen==1]; u=present[present.seen==0]
        case=f"participant {person:02d}"
        f="grating reports"
        write_groups(out,753+i,f,"How accurate were tilt choices on reported-seen and reported-unseen targets?",case,
                     proportion(s.correct),proportion(u.correct),"correct tilt when seen","correct tilt when unseen",s,u,
                     "Only matched experimental target-present trials with a valid tilt answer and error-free task record entered this comparison.",GABOR)
        x,y,detail=overlap(s,u,["session","block","contrast","tilt"])
        write_groups(out,773+i,f,"Does the tilt accuracy gap survive matching within the same block and display settings?",case,
                     x,y,"correct tilt when seen","correct tilt when unseen",s,u,detail,GABOR)
        write_groups(out,793+i,f,"How often did this participant report seeing a present or absent grating?",case,
                     proportion(present.seen),proportion(absent.seen),"seen given present","seen given absent",present,absent,
                     "These are a hit rate and a false-alarm rate. Both use valid error-free trials. Invalid or missing reports were excluded.",GABOR)
        l=u[u.tilt=="Left"]; r=u[u.tilt=="Right"]
        assert len(l)+len(r)==len(u)
        write_groups(out,813+i,f,"Did unseen tilt choices work equally well in both physical directions?",case,
                     proportion(l.correct),proportion(r.correct),"correct on left tilts","correct on right tilts",l,r,
                     "The average of these two readings is balanced accuracy on unseen targets when both directions are represented. A constant-side strategy yields 0.5 by this measure.",GABOR)
    return out

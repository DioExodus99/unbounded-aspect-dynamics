"""Score the fixed window and channel definitions on verified, paired EEG epochs."""
import csv
import hashlib
from pathlib import Path
import numpy as np

from epochs import filename, header
from records import PEOPLE,REGIONS

WINDOWS=((-100,0),(100,250),(300,500))
MEASURES=(("posterior mean","µV"),("frontal mean","µV"),("posterior left–right correlation","Pearson r"),("eye-channel difference RMS","µV"))


def eeg_phases(behavior,cache,manifest,sensitivity=None):
    with Path(manifest).open() as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    out=[]
    for i,person in enumerate(PEOPLE[:5]):
        channels=header(behavior,person)
        names=[ch for _,ch,_ in channels]
        scales=np.array([float(scale) for _,_,scale in channels])
        roi={k:[names.index(ch) for ch in names_here] for k,names_here in REGIONS.items()}
        selected=sum(roi.values(),[])
        pairs={}
        for row in rows:
            if int(row["person"])!=person:
                continue
            rank,seen=int(row["pair"]),int(row["seen"])
            raw=(cache/filename(person,rank,seen)).read_bytes()
            if hashlib.sha256(raw).hexdigest()!=row["sha256"]:
                raise ValueError("EEG epoch hash mismatch")
            x=np.frombuffer(raw,dtype="<f4").reshape(700,63)*scales
            good=np.isfinite(x[:,selected]).all() and np.ptp(x[:,selected],axis=0).max()<=150
            x-=x[:100].mean(axis=0)
            v=[]
            for a,b in WINDOWS:
                seg=x[a+200:b+200]
                left=seg[:,roi["left"]].mean(axis=1)
                right=seg[:,roi["right"]].mean(axis=1)
                eog=seg[:,roi["eyes"][0]]-seg[:,roi["eyes"][1]]
                corr=np.corrcoef(left,right)[0,1] if np.std(left)>0 and np.std(right)>0 else np.nan
                # Exploratory reference check on the same retained epochs. Difference channels remove any shared recording reference.
                bipolar_left=seg[:,names.index("O1")]-seg[:,names.index("PO7")]
                bipolar_right=seg[:,names.index("O2")]-seg[:,names.index("PO8")]
                bipolar_r=np.corrcoef(bipolar_left,bipolar_right)[0,1]
                v.append([float((left+right).mean()/2),float(seg[:,roi["front"]].mean()),float(corr),
                          float(np.sqrt(np.mean(eog*eog))),float(bipolar_r)])
            pairs.setdefault(rank,{})[seen]=(good,np.array(v))
        assert all(set(p)=={0,1} for p in pairs.values())
        kept=[(p[1][1],p[0][1]) for p in pairs.values() if p[1][0] and p[0][0]]
        if sensitivity is not None:
            for column,name in ((2,"regional means"),(4,"within-side differences")):
                for w,(a,b) in enumerate(WINDOWS):
                    change=[s[w,column]-u[w,column] for s,u in kept]
                    adjusted=[(s[w,column]-u[w,column])-(s[0,column]-u[0,column]) for s,u in kept]
                    assert np.isfinite(change).all()
                    sensitivity.append(dict(person=person,derivation=name,start_ms=a,end_ms=b,pairs=len(change),
                                            seen_minus_unseen=np.mean(change),difference_from_pre=np.mean(adjusted)))
        for w,(a,b) in enumerate(WINDOWS):
            for m,(measure,unit) in enumerate(MEASURES):
                true=[(s[w,m],u[w,m]) for s,u in kept if np.isfinite([s[w,m],u[w,m]]).all()]
                left,right=map(float,np.mean(true,axis=0)) if true else (None,None)
                phase=833+20*w+5*m+i
                out.append(dict(phase=phase,family="paired EEG",case=f"participant {person:02d}",
                       comparison=f"Does {measure} differ between seen and unseen reports at {a} to {b} ms?",
                       left_label=f"seen {measure}",right_label=f"unseen {measure}",left=left,right=right,
                       n_left=len(true),n_right=len(true),unit=unit,source="https://doi.org/10.1038/s41598-025-92490-y",
                       detail=f"The hash selected {len(pairs)} matched pairs. The joint amplitude screen retained {len(kept)}. "
                              f"{len(true)} supplied both readings for this measurement. All paired trials had a correct tilt response, "
                              "the same actual tilt and contrast, and came from the same participant, session and block. "
                              "The sample clock is relative to the EEG target marker."))
    return out

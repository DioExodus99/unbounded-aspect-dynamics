"""Build local per-record features from the two original DREAM archives. Never needs transcripts."""
import argparse
import io
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
from scipy.signal import welch

from perspective_stats import checked

SOURCES={"zhang":"00b17e29bd1776a4b77fa978b018a21969b3ad588fd76b0a15998126ef90b64c",
         "oudiette":"238450b2ad7653d6b82ab2b30ae0f3a150dde75ec4fbbded93b5fee99e58a0e6"}


def waveforms(data,study):
    h=data[:256]
    ns=int(h[252:256])
    offset=256
    fields=[]
    for width in [16,80,8,8,8,8,8,80,8,32]:
        fields.append([data[offset+j*width:offset+(j+1)*width].decode("latin-1").strip() for j in range(ns)])
        offset+=ns*width
    labels,_,_,pmin,pmax,dmin,dmax,_,samples,_=fields
    counts=np.array(samples,int)
    signal=np.frombuffer(data,offset=int(h[184:192]),dtype="<i2").reshape(-1,counts.sum())
    assert len(signal)==int(h[236:244])
    hz=counts[0]/float(h[244:252])
    def channel(name):
        j=labels.index(name)
        assert counts[j]==counts[0]
        start=counts[:j].sum()
        v=signal[:,start:start+counts[j]].flatten().astype(float)
        return (v-float(dmin[j]))*(float(pmax[j])-float(pmin[j]))/(float(dmax[j])-float(dmin[j]))+float(pmin[j])
    ref=channel("A2-REF") if study=="zhang" else 0
    suffix="-REF" if study=="zhang" else "-A2"
    channels={site:channel(site+suffix)-ref for site in ["O1","C3","Fp1"]}
    channels["eye"]=channel("LOC-A2" if study=="zhang" else "EOG G")
    return channels,int(round(hz))


def features(v,hz):
    if not np.isfinite(v).all() or np.ptp(v)==0 or np.mean(np.diff(v)==0)>.95:
        return [np.nan]*2
    freq,p=welch(v,fs=hz,nperseg=2*hz,noverlap=hz,detrend="linear")
    def power(lo,hi):return p[(freq>=lo)&(freq<hi)].sum()
    total=power(1,25)
    if total<=0:return [np.nan]*2
    return [power(1,4)/total,power(8,13)/total]


def prepare(root):
    rows=[]
    for study,digest in SOURCES.items():
        with ZipFile(checked(root,study+".zip",digest)) as z:
            members=[m for m in z.namelist() if "__MACOSX" not in m]
            paths={Path(m).name:m for m in members if m.lower().endswith(".edf")}
            rec=pd.read_csv(io.BytesIO(z.read(next(m for m in members if m.endswith("Records.csv")))))
            ids=pd.factorize(rec["Subject ID"],sort=True)[0]
            for idx,r in rec.iterrows():
                signals,hz=waveforms(z.read(paths[r.Filename]),study)
                row=dict(study=study,person=int(ids[idx]),stage=int(r["Last sleep stage"]),report=r.Experience,case=str(r["Case ID"]))
                for site,v in signals.items():
                    for window,start,end in [("early",50,30),("late",30,10)]:
                        slow,alpha=features(v[-start*hz:-end*hz],hz)
                        row[f"{site}_{window}_slow"]=slow
                        row[f"{site}_{window}_alpha"]=alpha
                rows.append(row)
    df=pd.DataFrame(rows)
    assert not df.duplicated(["study","case"]).any()
    df.to_csv(root/"perspective_eeg.csv",index=False,float_format="%.9f")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root",type=Path)
    prepare(parser.parse_args().root)

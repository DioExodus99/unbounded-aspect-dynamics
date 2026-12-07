"""Reproduce spectral and timing features of fixed 12-second resting EEG excerpts."""
import hashlib
import json
import re
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.signal import welch,resample_poly
from scipy.stats import spearmanr
from perspective_stats import run

MANIFEST=Path(__file__).parent/"action_sources"/"sedation_segments.json"
BASE="https://s3.amazonaws.com/openneuro.org/ds005620/"


def obtain(path,url,digest,byte_range=None):
    if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==digest:
        return path.read_bytes()
    headers={"Range":f"bytes={byte_range[0]}-{byte_range[1]}"} if byte_range else {}
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=90) as response:
        if byte_range and (response.status!=206 or not response.headers["Content-Range"].startswith(f"bytes {byte_range[0]}-{byte_range[1]}/")):
            raise ValueError("Unexpected partial content")
        data=response.read()
    if hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError(f"Checksum mismatch for {path.name}")
    path.write_bytes(data)
    return data


def prepare(root):
    folder=root/"segments";folder.mkdir(parents=True,exist_ok=True)
    rows=[]
    for record in json.loads(MANIFEST.read_text()):
        key=record["key"]; path=record["path"]; data_url=BASE+path[:-4]+"eeg"
        head=obtain(folder/(key+".vhdr"),BASE+path,record["header_sha256"]).decode("utf-8-sig")
        data=obtain(folder/(key+".bin"),data_url,record["segment_sha256"],(record["start"],record["end"]))
        assert "BinaryFormat=IEEE_FLOAT_32" in head and "DataOrientation=MULTIPLEXED" in head
        chan=re.findall(r"^Ch\d+=([^,]+),[^,]*,([\d.]+),([^\r\n]+)",head,re.M)
        names=[c[0] for c in chan]; scale=np.array([float(c[1]) for c in chan])
        fs=round(1e6/float(re.search(r"SamplingInterval=([.0-9]+)",head)[1]))
        assert fs==5000 and all("V" in c[2] for c in chan)
        raw=np.frombuffer(data,dtype="<f4").reshape(-1,len(chan))
        assert len(raw)==fs*12
        scalp=[j for j,n in enumerate(names) if n not in ("VEOG","HEOG","EMG")]
        ref=(raw[:,scalp]@scale[scalp])/len(scalp)
        sites=["O1","F3","C3","VEOG","HEOG"]
        waves=np.column_stack([raw[:,names.index(n)]*scale[names.index(n)]-(ref if n in sites[:3] else 0) for n in sites])
        waves=resample_poly(waves,1,20,axis=0)
        # Discard the first/last second to limit edge effects from resampling.
        waves=waves[250:-250]
        state="EC" if "_acq-EC" in key else "EO" if "_acq-EO" in key else "SED"
        row=dict(person=key.split("_")[0],state=state,run=int(key.split("run-")[-1]) if "run-" in key else 0)
        for j,n in enumerate(sites):
            v=waves[:,j]
            f,ps=welch(v,fs=250,nperseg=500,noverlap=250,detrend="linear")
            def band(lo,hi):return ps[(f>=lo)&(f<hi)].sum()
            row[n+"_rms"]=float(v.std())
            for tag,lo,hi in [("slow",1,4),("alpha",8,13),("beta",13,25)]:
                row[n+"_"+tag]=float(band(lo,hi)/band(1,25))
            p=ps[(f>=1)&(f<25)];p=p/p.sum()
            row[n+"_entropy"]=float(-(p*np.log2(np.maximum(p,1e-20))).sum()/np.log2(len(p)))
        def cor(a,b):
            return float(np.corrcoef(a,b)[0,1])
        row["OF_corr"]=cor(waves[:,0],waves[:,1])
        row["OF_corr_shift"]=cor(waves[:,0],np.roll(waves[:,1],250))
        row["OF_diff_uv"]=float(np.std(waves[:,0]-waves[:,1]))
        # Ten nonoverlapping 1-s band estimates per site, kept in temporal order.
        powers=[]
        for j in [0,1]:
            f,ps=welch(waves[:,j].reshape(10,250),fs=250,nperseg=250,detrend="linear")
            powers.append(ps[:,(f>=8)&(f<13)].sum(1)/ps[:,(f>=1)&(f<25)].sum(1))
        a,b=powers
        row["envelope"]=float(spearmanr(a,b).statistic)
        row["null_envelope"]=float(np.mean([spearmanr(a,np.roll(b,k)).statistic for k in range(1,len(a))]))
        row["alpha_change"]=float(np.mean(a[-3:])-np.mean(a[:3]))
        rows.append(row)
    frame=pd.DataFrame(rows)
    assert len(frame)==91 and not frame.duplicated(["person","state","run"]).any()
    frame.to_csv(root/"action_sedation.csv",index=False,float_format="%.10g")
    return {"processed recordings":len(rows)}


if __name__=="__main__":
    run(prepare)

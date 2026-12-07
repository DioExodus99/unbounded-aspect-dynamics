"""Extract sequence statistics from equal-length resting and pre-awakening EEG windows."""
import io
import json
import math
import re
from pathlib import Path
from zipfile import ZipFile
import numpy as np
import pandas as pd
from scipy.signal import detrend, resample_poly
from scipy.stats import rankdata
from sklearn.metrics import mutual_info_score
from prepare_action_sedation import MANIFEST, BASE, obtain
from prepare_perspective_eeg import SOURCES, waveforms
from perspective_stats import checked


def entropy(labels):
    _, counts = np.unique(labels, return_counts=True)
    p = counts / counts.sum()
    return float(-p @ np.log2(p))


def phrase_count(bits):
    # LZ78 incremental dictionary parsing. A remaining incomplete suffix counts once.
    known = set()
    phrase = 1
    for bit in bits:
        phrase = 2*phrase + int(bit)
        if phrase not in known:
            known.add(phrase)
            phrase = 1
    return len(known) + int(phrase != 1)


def patterns(x, spacing=1):
    windows = np.column_stack([x[i*spacing:len(x)-(2-i)*spacing] for i in range(3)])
    ranks = np.argsort(windows, axis=1, kind="stable")
    return ranks @ np.array([9,3,1])


def features(a, b, eye, rng):
    out = {}
    for name, v in (("back",a),("front",b),("eye",eye)):
        v = detrend(v)
        bit = v > np.median(v)
        fft = np.fft.rfft(v)
        angles = rng.uniform(0, 2*np.pi, len(fft))
        angles[0] = angles[-1] = 0
        surrogate = np.fft.irfft(fft*np.exp(1j*angles), n=len(v))
        rate = phrase_count(bit)
        out[name+"_phrases"] = rate
        out[name+"_excess"] = rate - phrase_count(surrogate > np.median(surrogate))
        out[name+"_perm"] = entropy(patterns(v))/np.log2(6)
        out[name+"_slowperm"] = entropy(patterns(v,5))/np.log2(6)
        out[name+"_transitions"] = np.mean(bit[:-1] != bit[1:])
        out[name+"_rms"] = np.std(v)
    p, q = patterns(detrend(a)), patterns(detrend(b))
    def info(x,y):return mutual_info_score(x,y)/np.log(2)
    out["motif_information"] = info(p,q)
    out["shifted_information"] = np.mean([info(p,np.roll(q,s)) for s in (97,153,219,271,347)])
    out["aligned_excess"] = out["motif_information"] - out["shifted_information"]
    return out


def clean_waves(waves,hz):
    # Twelve seconds are input so the first and last resampled seconds can be discarded.
    if not np.isfinite(waves).all() or any(np.ptp(x)==0 or np.mean(np.diff(x)==0)>.95 for x in waves.T):
        return None
    div = math.gcd(100,hz)
    v = resample_poly(waves,100//div,hz//div,axis=0)[100:-100]
    assert v.shape==(1000,3)
    return v


def summarize(v, key):
    import hashlib
    if v is None:
        return {"usable":0}
    seed=int.from_bytes(hashlib.sha256(key.encode()).digest()[:8],"little")
    rng=np.random.default_rng(seed)
    values=[features(*half.T,rng) for half in np.split(v,2)]
    out={k:(values[0][k]+values[1][k])/2 for k in values[0]}
    out["back_half_change"]=values[1]["back_perm"]-values[0]["back_perm"]
    return {"usable":1,**out}


def prep_sed(root):
    rows=[]
    for rec in json.loads(MANIFEST.read_text()):
        key=rec["key"];path=rec["path"];folder=root/"segments";folder.mkdir(exist_ok=True,parents=True)
        hdr=obtain(folder/(key+".vhdr"),BASE+path,rec["header_sha256"]).decode("utf-8-sig")
        blob=obtain(folder/(key+".bin"),BASE+path[:-4]+"eeg",rec["segment_sha256"],(rec["start"],rec["end"]))
        channels=re.findall(r"^Ch\d+=([^,]+),[^,]*,([.0-9]+),([^\r\n]+)",hdr,re.M)
        names=[c[0] for c in channels];scale=np.array([float(c[1]) for c in channels])
        raw=np.frombuffer(blob,dtype="<f4").reshape(-1,len(names))
        fs=round(1e6/float(re.search(r"SamplingInterval=([.0-9]+)",hdr)[1]))
        scalp=[j for j,n in enumerate(names) if n not in ("VEOG","HEOG","EMG")]
        ref=(raw[:,scalp]@scale[scalp])/len(scalp)
        signals=np.column_stack([raw[:,names.index(n)]*scale[names.index(n)]-(ref if n!="VEOG" else 0) for n in ("O1","F3","VEOG")])
        state="EC" if "_acq-EC" in key else "EO" if "_acq-EO" in key else "SED"
        rows.append({"person":key.split("_")[0],"state":state,"key":key,**summarize(clean_waves(signals,fs),key)})
    assert len(rows)==91
    pd.DataFrame(rows).to_csv(root/"timing_sed.csv",index=False,float_format="%.12g")


def prep_dream(root):
    rows=[]
    for study,sha in SOURCES.items():
        with ZipFile(checked(root,study+".zip",sha)) as z:
            names=[n for n in z.namelist() if "__MACOSX" not in n]
            by_name={Path(n).name:n for n in names if n.lower().endswith(".edf")}
            records=pd.read_csv(io.BytesIO(z.read(next(n for n in names if n.endswith("Records.csv")))))
            people=pd.factorize(records["Subject ID"],sort=True)[0]
            for j,r in records.iterrows():
                waves,fs=waveforms(z.read(by_name[r.Filename]),study)
                seg=np.column_stack([waves[n][-31*fs:-19*fs] for n in ("O1","Fp1","eye")])
                key=study+"-"+str(r["Case ID"])
                rows.append({"study":study,"person":int(people[j]),"stage":int(r["Last sleep stage"]),
                             "report":r.Experience,"case":key,**summarize(clean_waves(seg,fs),key)})
    assert len(rows)==554
    pd.DataFrame(rows).to_csv(root/"timing_dream.csv",index=False,float_format="%.12g")


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("dataset",choices=["sed","dream"])
    args=parser.parse_args()
    (prep_sed if args.dataset=="sed" else prep_dream)(args.directory)

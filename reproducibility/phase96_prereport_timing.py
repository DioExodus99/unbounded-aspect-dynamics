"""Test two-bin EEG timing beyond unordered power before a perceptual report."""
import re
import struct
import zlib
from collections import defaultdict
import hashlib
from zipfile import ZipFile

import numpy as np
import pandas as pd
from scipy.signal import detrend
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler

from phase86_constant_image import checked, command, summary

REGIONS = (["Fz","Cz"], ["P7","P8","PO7","PO3","POz","PO4","PO8","O1","Oz","O2"])
EYES = ["Veog","Heog"]
BASE = ["theta_mean","alpha_mean","theta_abs_change","alpha_abs_change","eye_mean","eye_change"]
ORDER = ["theta_change","alpha_change"]


def recordings(path):
    # The checksum-verified public ZIP ends inside a member and has no central directory.
    # Read complete local entries only. Never extract file names to the filesystem.
    groups = defaultdict(dict)
    with path.open("rb") as f:
        while len(header := f.read(30)) == 30:
            sig, _, flags, method, _, _, crc, size, raw_size, n, extra = struct.unpack("<4s5H3I2H",header)
            if sig != b"PK\x03\x04" or flags & 8:
                raise ValueError("Unexpected archive layout")
            name = f.read(n).decode()
            f.seek(extra,1)
            if f.tell()+size > path.stat().st_size:
                break
            match = re.fullmatch(r"EEG/(P\d+)_([^/]+)/[^/]+\.(vhdr|vmrk|eeg)",name)
            if match:
                groups[match[1]][match[3]] = (f.tell(),size,raw_size,crc,method)
            f.seek(size,1)
        for person, entries in sorted(groups.items()):
            if set(entries)!={"eeg","vmrk","vhdr"}:
                continue
            parts = {}
            for name,(pos,size,raw_size,crc,method) in entries.items():
                f.seek(pos)
                if method != 8:
                    raise ValueError("Expected DEFLATE")
                data = zlib.decompress(f.read(size),-15)
                if len(data)!=raw_size or zlib.crc32(data)!=crc:
                    raise ValueError("Invalid recording member")
                parts[name] = data
            yield person, parts


def intervals(markers):
    pure = {**{i:"red" if i%2 else "green" for i in range(1,9)},
            201:"red",205:"red",202:"green",206:"green"}
    starts = {50:"rivalry",60:"replay"}
    current = previous = None
    for code, sample in re.findall(r"=Stimulus,S\s*(\d+),(\d+),",markers):
        code, sample = int(code),int(sample)-1
        if code in starts:
            current, previous = starts[code], None
        elif code in (51,61):
            current = previous = None
        elif current:
            allowed = range(1,11) if current=="rivalry" else (201,202,205,206,209,210)
            if code not in allowed:  # physical replay triggers are not keypresses
                continue
            if previous is not None:
                old, start = previous
                if old in pure and code not in (10,210) and pure.get(code) != pure[old] and 1650 <= sample-start <= 7500:
                    yield current, pure[old], sample
            previous = (code,sample)


def window_features(raw, rows, end):
    # 500 Hz, two adjacent 500 ms bins; all processing stays inside the chosen window.
    x = raw[end-500:end,rows["channels"]].astype(float)*rows["scales"]
    n = rows["n_cortex"]
    frontal = rows["n_frontal"]
    cortex = x[:,:n] - x[:,n:n+2].mean(axis=1,keepdims=True)
    eyes = x[:,n+2:]
    if np.ptp(cortex,axis=0).max()>150 or np.ptp(eyes,axis=0).max()>150:
        return None
    bins = detrend(cortex.reshape(2,250,n),axis=1)
    power = np.abs(np.fft.rfft(bins*np.hanning(250)[None,:,None],axis=1))**2
    theta = np.log1p(power[:,3,:frontal].mean(axis=1))
    alpha = np.log1p(power[:,4:7,frontal:].mean(axis=(1,2)))
    eye = np.log1p(detrend(eyes.reshape(2,250,2),axis=1).var(axis=(1,2)))
    t, a, e = theta[1]-theta[0], alpha[1]-alpha[0], eye[1]-eye[0]
    return [theta.mean(),alpha.mean(),abs(t),abs(a),eye.mean(),e,t,a]


def bad_channels(root):
    path = root / "05_INFO_FILES_preproc.zip"
    with path.open("rb") as stream:
        if hashlib.file_digest(stream,"sha256").hexdigest() != "f7dc9b647d31ded3ac17783dfd376de201bff4638d483cb0a5e4645367ca5bb8":
            raise ValueError("Unexpected channel information")
    result = {}
    with ZipFile(path) as archive:
        for name in archive.namelist():
            match = re.search(r"/(P\d+)_.*_info_preproc\.m$",name)
            if match:
                config = archive.read(name).decode("latin1")
                names = re.search(r"part\.Bad_channel\s*=\s*\{([^}]*)",config)[1]
                result[match[1]] = set(re.findall(r"'(\w+)'",names))
    return result


def features(root):
    rows, audit = [], defaultdict(int)
    bad = bad_channels(root)
    for person, parts in recordings(checked(root,"EEG.zip")):
        header = parts["vhdr"].decode("utf-8-sig")
        if any(s not in header for s in ("DataOrientation=MULTIPLEXED","BinaryFormat=INT_16",
                                          "NumberOfChannels=64","SamplingInterval=2000")):
            raise ValueError("Unexpected BrainVision format")
        labels = {name:(int(i)-1,float(res)) for i,name,res in
                  re.findall(r"^Ch(\d+)=([^,]+),[^,]*,([\d.]+),µV",header,re.M)}
        audit["complete_recordings"] += 1
        frontal, posterior = [[x for x in region if x not in bad[person]] for region in REGIONS]
        if not frontal or not posterior or bad[person].intersection(["RM","LM"]+EYES):
            continue
        chosen = [labels[x] for x in frontal+posterior+["RM","LM"]+EYES]
        cols = {"channels":[i for i,_ in chosen],"scales":[s for _,s in chosen],
                "n_cortex":len(frontal)+len(posterior),"n_frontal":len(frontal)}
        raw = np.frombuffer(parts["eeg"],dtype="<i2").reshape(-1,64)
        for task, color, sample in intervals(parts["vmrk"].decode("utf-8-sig")):
            audit[task+"_candidate_pairs"] += 1
            if not 1150 <= sample < len(raw):
                raise ValueError("Marker outside recording")
            # Far [-2.3,-1.3] and near [-1.1,-.1] seconds relative to the next changed report.
            pair = [window_features(raw,cols,sample-d) for d in (650,50)]
            if None in pair:
                continue
            for near, vector in enumerate(pair):
                rows.append([person,task,color,near,*vector])
            audit[task+"_retained_pairs"] += 1
    return pd.DataFrame(rows,columns=["person","task","color","near",*BASE,*ORDER]),dict(audit)


def evaluate(data, target, balance_color=False):
    score_rows = []
    for pid in sorted(data.person.unique()):
        train = data[data.person.ne(pid) & data.task.eq("rivalry")]
        if balance_color:
            train = train[train.groupby("person")[target].transform("nunique")==2]
        if train[target].nunique()!=2:
            raise ValueError("Training labels incomplete")
        units = ["person",target] if balance_color else ["person"]
        weights = 1/train.groupby(units)[target].transform("size")
        weights *= len(train)/weights.sum()
        fitted = {}
        for name, names in (("unordered",BASE),("ordered",BASE+ORDER)):
            scaler = StandardScaler().fit(train[names],sample_weight=weights)
            model = LogisticRegression(max_iter=500,C=1,tol=1e-8).fit(
                scaler.transform(train[names]),train[target],sample_weight=weights)
            fitted[name] = names,scaler,model
        for task,g in data[data.person.eq(pid)].groupby("task"):
            if g[target].nunique()!=2:
                continue
            w = 1/g.groupby(target)[target].transform("size") if balance_color else np.ones(len(g))
            r = {"person":pid,"task":task,"n":len(g)}
            for name,(names,scaler,model) in fitted.items():
                p = model.predict_proba(scaler.transform(g[names]))[:,1]
                r[name] = np.average((g[target]-p)**2,weights=w)
                r[name+"_auc"] = roc_auc_score(g[target],p)
            score_rows.append(r)
    frame = pd.DataFrame(score_rows)
    result = {}
    for task,g in frame.groupby("task"):
        diff = g.unordered-g.ordered
        result[task] = {"people":len(g),"windows":int(g.n.sum()),"brier_unordered":float(g.unordered.mean()),
                        "brier_ordered":float(g.ordered.mean()),"order_gain":summary(diff),
                        "people_improved":int((diff>0).sum()),
                        "auc_unordered":float(g.unordered_auc.mean()),"auc_ordered":float(g.ordered_auc.mean())}
    return result


def compute(root):
    data,audit = features(root)
    return {"screen":audit,"held_out":evaluate(data,"near")}


if __name__ == "__main__":
    command(compute)

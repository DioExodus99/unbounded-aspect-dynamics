"""Reanalyze Cohen et al. condition-average EEG from the public BrainVision histories."""
import argparse
import csv
import hashlib
import shutil
import struct
import urllib.request
from pathlib import Path

import numpy as np
import olefile
import openpyxl
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "results/eeg_no_report"
DELAYS = (17, 33, 50, 67, 83)
TASKS = {"R": "report", "NR": "no_report"}
COMPONENTS = {
    "P1": ((41,42,43,44,45,53,54,55,56,57), 100, 140, "P1"),
    "N2": ((1,2,3,4,5,6,7,8,9,10,11,17,18,19), 250, 290, "N2"),
    "P3b": ((1,4,5,6,13,14,15), 300, 500, "P3"),
}


def inputs(cache, download):
    cache.mkdir(exist_ok=True, parents=True)
    with (HERE/"sources.tsv").open() as f:
        records = list(csv.DictReader(f, delimiter="\t"))
    for r in records:
        path = cache/r["file"]
        if download and not path.exists():
            temp = path.with_suffix(path.suffix+".part")
            with urllib.request.urlopen(r["download"], timeout=160) as src, temp.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            temp.replace(path)
        with path.open("rb") as f:
            assert path.stat().st_size == int(r["bytes"]) and hashlib.file_digest(f, "sha256").hexdigest() == r["sha256"], path
    return [cache/r["file"] for r in records]


def properties(blob):
    # Analyzer's property-name references are indices into the preceding key list.
    keys, values, pos = [], {}, 16
    while pos < len(blob):
        ch, n, m, kind, ref = struct.unpack_from("<iiiiB", blob, pos)
        pos += 17
        name, val = blob[pos:pos+n], blob[pos+n:pos+n+m]
        pos += n+m
        key = keys[int.from_bytes(name,"little")] if ref else name.decode()
        keys.append(key)
        if kind in (3,4):
            val = int.from_bytes(val, "little", signed=True)
        elif kind == 6:
            val = struct.unpack("<d",val)[0]
        elif kind == 0:
            val = val.decode(errors="replace")
        values[ch,key] = val
    assert pos == len(blob)
    return values


def extract(path):
    participant = int(path.stem.removeprefix("delcul"))
    observations, vectors = [], []
    with olefile.OleFileIO(path) as archive:
        def stream(keys):
            return archive.openstream(keys).read()
        nodes = {}
        for k in archive.listdir():
            if k[-1] == "Name":
                name = stream(k).rstrip(b"\0").decode(errors="replace")
                if name.endswith("m_ref_sub_mask"):
                    assert name not in nodes
                    nodes[name] = k[:-1]
        for tag, task in TASKS.items():
            for delay in DELAYS:
                name = f"soa_{delay}_{tag}_timelock_stim_m_ref_sub_mask"
                node = nodes[name]
                assert f"mask_only_{tag}_timelock_soa_{delay}_m_ref" in stream(node+["Description"]).decode()
                marker = struct.unpack("<5i",stream(node+["MarkerIndex"]))
                assert marker[0]==-1 and marker[2]==1
                zero = marker[1]
                children = [n for n in archive.listdir(storages=True, streams=False) if n[:-1] == node]
                pool = next(k for k in children if stream(k+["Name"]).rstrip(b"\0").decode().endswith("_pooling"))
                p = properties(stream(pool+["Properties"]))
                length = p[-1,"BrainVision.DatasetLength"]
                dt = p[-1,"BrainVision.SamplingInterval"]/1000
                count = p[-1,"BrainVision.AveragedSegments"]
                assert dt == 2 and zero == 650 and length == 1300 and count>0, (participant, task, delay)
                # The segmentation reference was the mask. The edited Time 0 marker
                # is the face onset, earlier by approximately one SOA.
                mask_ref = p[-1,"BrainVision.RefMarkerPosition"]
                assert abs((mask_ref-zero)*dt-delay)<=1
                labels = {v:k for (k,prop),v in p.items() if prop=="BrainVision.Name" and k>=0}
                voltage = np.frombuffer(stream(node+["Data"]), dtype="<f4").reshape(length,-1)
                assert len(labels)==voltage.shape[1] and np.isfinite(voltage).all()
                times = (np.arange(length)-zero)*dt
                pool_children = [k for k in archive.listdir(storages=True, streams=False) if k[:-1]==pool]
                pooled = {stream(k+["Name"]).rstrip(b"\0").decode():k for k in pool_children}
                for component,(electrodes,lo,hi,stored) in COMPONENTS.items():
                    child = pooled[f"soa_{delay}_{tag}_timelock_stim_m_ref_sub_mask_pool_{stored}"]
                    desc = stream(child+["Description"]).decode().split("Pools:")[-1].split(":")[-1]
                    assert sorted(map(int,desc.strip(" \r\n\x00").split())) == sorted(electrodes)
                    ids = [labels[str(v)] for v in electrodes]
                    window = (times>=lo)&(times<=hi)
                    scalp = np.mean(voltage[window][:,ids],axis=0,dtype=float)
                    observations.append((participant,task,delay,component,scalp.mean(),count))
                    if component=="N2":
                        vectors.append((participant,task,delay,*scalp))
    return observations, vectors


def stats_row(data):
    data = np.asarray(data,dtype=float)
    mean = data.mean()
    margin = stats.t.ppf(.975,len(data)-1)*stats.sem(data)
    return (len(data),mean,mean-margin,mean+margin,int((data<0).sum()),int((data>0).sum()))


def get_behavior(path, participants):
    workbook = openpyxl.load_workbook(path,data_only=True,read_only=True)
    records = []
    for sheet,endpoint in (("Report Condition","face hit rate"),("No-report Condition","ring hit rate")):
        for row in workbook[sheet].values:
            if row[0] in participants:
                for delay,rate in zip(DELAYS,row[1:6]):
                    if rate is None:
                        continue
                    assert 0<=rate<=1
                    records.append((int(row[0]),endpoint,delay,float(rate)))
    df=pd.DataFrame(records,columns=["id","endpoint","delay_ms","hit_rate"])
    assert len(df)==len(participants)*10-1
    assert not ((df.id==1056) & (df.endpoint=="ring hit rate") & (df.delay_ms==50)).any()
    return df


def paired_results(frame):
    wide=frame.pivot(index="id",columns=["component","task","delay_ms"],values="uV")
    out, differences = [], {}
    for comp in COMPONENTS:
        for task in TASKS.values():
            a=wide[comp,task]
            differences[comp,task]=(a[67]+a[83]-a[17]-a[33])/2
        differences[comp,"no_report_minus_report"]=differences[comp,"no_report"]-differences[comp,"report"]
    for (comp,task),values in differences.items():
        out.append((comp,task,*stats_row(values)))
    return out


def transfer(frame):
    patterns = {}
    for task in TASKS.values():
        data = frame[frame.task==task].drop(columns="task").set_index(["id","delay_ms"]).sort_index()
        contrasts = (data.xs(67,level=1)+data.xs(83,level=1)-data.xs(17,level=1)-data.xs(33,level=1))/2
        v = contrasts.to_numpy()
        patterns[task] = v-v.mean(axis=1,keepdims=True)
    results = []
    for source,training in patterns.items():
        for target,test in patterns.items():
            projections = np.sum((training.sum(axis=0)-training)*test,axis=1)/(len(training)-1)
            results.append((source,target,len(test),int(sum(projections>0)),int(sum(projections==0))))
    return results


def write(name, df):
    df.to_csv(OUT/name,index=False,sep="\t",float_format="%.8g")


def main(cache,download):
    paths=inputs(cache,download)
    obs,vec=[],[]
    for path in paths:
        if path.suffix==".ehst2":
            a,b=extract(path)
            obs.extend(a)
            vec.extend(b)
    df=pd.DataFrame(obs,columns=["id","task","delay_ms","component","uV","averaged_face_trials"])
    vectors=pd.DataFrame(vec,columns=["id","task","delay_ms",*COMPONENTS["N2"][0]])
    ids=sorted(df.id.unique())
    assert len(ids)==40 and len(df)==1200 and len(vectors)==400
    behavior=get_behavior(next(p for p in paths if p.suffix==".xlsx"),ids)
    OUT.mkdir(exist_ok=True,parents=True)
    write("participant_means.tsv",df)
    write("n2_channels.tsv",vectors)
    write("behavior_by_condition.tsv",behavior.groupby(["endpoint","delay_ms"]).hit_rate.agg(["size","mean"]).reset_index())
    cohorts={"later_25":ids[15:],"initial_15":ids[:15],"all_40":ids}
    summary, pattern, curves, adjacent = [],[],[],[]
    for group,people in cohorts.items():
        data=df[df.id.isin(people)]
        summary.extend((group,*row) for row in paired_results(data))
        pattern.extend((group,*row) for row in transfer(vectors[vectors.id.isin(people)]))
        for (comp,task,delay),cell in data.groupby(["component","task","delay_ms"]):
            curves.append((group,comp,task,delay,*stats_row(cell.uV)[:4]))
        for (ep,delay),cell in behavior[behavior.id.isin(people)].groupby(["endpoint","delay_ms"]):
            curves.append((group,"behavior",ep,delay,*stats_row(cell.hit_rate)[:4]))
        nr=data[(data.task=="no_report") & (data.component=="N2")].pivot(index="id",columns="delay_ms",values="uV")
        for lo,hi in zip(DELAYS,DELAYS[1:]):
            fit=stats.ttest_rel(nr[lo],nr[hi])
            adjacent.append((group,lo,hi,fit.statistic,fit.pvalue))
    write("contrasts.tsv",pd.DataFrame(summary,columns=["cohort","component","task","n","mean_uV","lo95_uV","hi95_uV","negative","positive"]))
    write("pattern_transfer.tsv",pd.DataFrame(pattern,columns=["cohort","train_task","test_task","n","positive","ties"]))
    write("curves.tsv",pd.DataFrame(curves,columns=["cohort","component","task_or_endpoint","delay_ms","n","mean","lo95","hi95"]))
    write("adjacent_n2.tsv",pd.DataFrame(adjacent,columns=["cohort","short_ms","long_ms","paired_t","p_two_sided"]))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache",type=Path)
    parser.add_argument("--download",action="store_true")
    args=parser.parse_args()
    main(args.cache,args.download)

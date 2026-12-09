"""Reconstruct episode clocks by joining runs and recheck the published phase scores."""
import csv
import sys
from collections import Counter
from pathlib import Path
import numpy as np
from inputs import read


def table(name):
    with (out/(name+".tsv")).open() as stream:
        return list(csv.DictReader(stream,delimiter="\t"))


def key(row):
    return (int(row["phase"]),row["partition"],int(row["time_ps"]),int(row["sodium"]),int(row["chloride"]))


source,out = map(Path,sys.argv[1:])
distance,cluster,ions,audit = read(source)
rows = table("episodes")
published = {key(r):int(r["first_exit_ps"]) if r["first_exit_ps"] else None for r in rows}
reconstructed = {}
for partition,lo,hi in (("train",0,1190),("test",1210,2000)):
    for ni,na in enumerate(ions[0]):
        for ci,cl in enumerate(ions[1]):
            for phase,r,g in ((17159,3.48,1),(17160,3.48,2),(17161,3.2,1),(17162,3.2,2),
                              (17163,4.,1),(17164,4.,2)):
                frames = np.flatnonzero(distance[lo//10:hi//10+1,ni,ci]<=r)
                for contiguous in np.split(frames,np.flatnonzero(np.diff(frames)>g)+1):
                    if not len(contiguous):
                        continue
                    begin,end = int(contiguous[0]),int(contiguous[-1])
                    anchor = lo+10*begin
                    if begin<g or anchor+100+10*(g-1)>hi:
                        continue
                    first_exit = (end+1-begin)*10
                    reconstructed[phase,partition,anchor,na,cl] = first_exit if first_exit<=100 else None
            c = cluster[:,ni,ci]
            for t in range(lo+10,hi-99,10):
                if c[t-10] or not c[t]:
                    continue
                for phase,step in ((17165,1),(17166,10)):
                    brk = next((offset for offset in range(step,101,step) if not c[t+offset]),None)
                    reconstructed[phase,partition,t,na,cl] = brk
assert len(rows)==len(published)
assert reconstructed==published

for item in table("scores"):
    if item["subset"]!="all":
        continue
    p = int(item["phase"])
    dt = 1 if p==17165 else 10
    train = [v or 101 for k,v in reconstructed.items() if k[:2]==(p,"train")]
    actual = [v or 101 for k,v in reconstructed.items() if k[:2]==(p,"test")]
    horizons = range(dt,101,dt)
    if item["method"]=="empirical":
        probs = [sum(d>t for d in train)/len(train) for t in horizons]
    else:
        q = float(item["q"])
        probs = [q**(t//dt) for t in horizons]
    duration = dt*(1+sum(probs[:-1]))
    truth = sum(min(100,d) for d in actual)/len(actual)
    err = np.mean([(prob-(d>t))**2 for d in actual for t,prob in zip(horizons,probs)])
    assert np.allclose([duration,truth,abs(duration-truth),err],
                       [float(item[k]) for k in ("forecast_mean_ps","observed_mean_ps","abs_mean_error_ps","brier")])
counts = Counter((r["phase"],r["perspective"]) for r in table("questions"))
assert counts == Counter((str(p),word) for p in range(17159,17167)
                         for word in ("Who","What","Where","Why","When","How","If","Can"))
print(f"Verified {len(rows)} episode records by an alternate extraction, all eight main comparisons and 64 questions.")

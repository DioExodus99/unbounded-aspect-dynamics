"""Follow one molecular identity across consecutive saved frames."""
import argparse
import gzip
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent/"bridge_water"))
from analyze import NEW, load_frames, mic


def verify_coordinates():
    for line in (HERE.parent/"bridge_water/trajectories.sha256").read_text().splitlines():
        expected, filename = line.split(maxsplit=1)
        assert hashlib.sha256((ROOT/filename).read_bytes()).hexdigest() == expected


def follow(seed):
    pos, length, atoms = load_frames(ROOT/"results/bridge_water/trajectories"/str(seed))
    water, salt, chloride = (atoms[k] for k in ("O", "Na", "Cl"))
    box = length[:, None, None]
    oxy = pos[:, water]
    distances = lambda x: np.linalg.norm(mic(x, box), axis=-1)
    cl_o = np.stack([distances(oxy-pos[:, c, None]) for c in chloride], axis=1)
    last = len(pos)-1
    records = []
    for si, na in enumerate(salt):
        na_o = distances(oxy-pos[:, na, None])
        na_cl = distances(pos[:, chloride]-pos[:, na, None])
        nearest = na_cl.argmin(axis=1)
        for ci, cl in enumerate(chloride):
            inside_na, inside_cl = na_o <= .32, cl_o[:, ci] <= .36
            shared = inside_na & inside_cl
            starts = shared[1:] & ~shared[:-1]
            eligible = (nearest == ci) & (na_cl[:,ci] >= .40) & (na_cl[:,ci] <= .60)
            frame, wi = np.where(starts & eligible[1:, None])
            for f, w in zip(frame+1, wi):
                future = shared[f:, w]
                absent = np.flatnonzero(~future)
                strict = int(absent[0]) if len(absent) else last-f
                event = bool(len(absent))
                double = np.flatnonzero(~future[:-1] & ~future[1:])
                tolerant = int(double[0]) if len(double) else max(last-f-1, 0)
                end = f+strict
                route = "censored"
                if event:
                    route = ("Cl" if inside_na[end,w] else "Na" if inside_cl[end,w] else "both")
                oxygen = water[w]
                hs = pos[f, [oxygen+1, oxygen+2]]
                to_o = mic(pos[f,oxygen]-hs, length[f])
                to_cl = mic(pos[f,cl]-hs, length[f])
                cosines = np.sum(to_o*to_cl, axis=1)/(np.linalg.norm(to_o, axis=1)*np.linalg.norm(to_cl, axis=1))
                angle = np.degrees(np.arccos(np.clip(np.min(cosines),-1,1)))
                records.append((seed, int(na), int(cl), int(oxygen), int(f), float(na_o[f,w]),
                                float(cl_o[f,ci,w]), float(angle), int(angle >= 140), strict, int(event),
                                tolerant, int(bool(len(double))), route))
    columns = ["seed","Na_atom","Cl_atom","O_atom","start_frame","na_o_nm","cl_o_nm","angle_deg",
               "oriented","strict_frames","strict_exit","tolerant_frames","tolerant_exit","first_loss"]
    return pd.DataFrame(records, columns=columns)


def survival(frame, mode):
    times = frame[mode+"_frames"].to_numpy()
    events = frame[mode+"_exit"].to_numpy(bool)
    surv = 1.0
    at_four = 1.0
    median = None
    for step in np.unique(times[events]):
        risk = (times >= step).sum()
        surv *= 1-np.sum((times == step) & events)/risk
        if step <= 4:
            at_four = surv
        if median is None and surv <= .5:
            median = float(step/4)
    return {"median_ps": median, "survival_through_1ps": at_four, "censored": int((~events).sum())}


def summarize(df):
    eligible = df[df.start_frame <= 396].copy()
    eligible["persists"] = (eligible.strict_frames > 4) | (eligible.strict_exit == 0)
    groups = eligible.groupby("oriented").persists.agg(["mean","size"])
    weighted = []
    support = [0,0]
    for _, block in eligible.groupby([np.floor(eligible.na_o_nm/.01), np.floor(eligible.cl_o_nm/.01)]):
        a, b = [block.persists[block.oriented == flag] for flag in (1,0)]
        if len(a) and len(b):
            weighted.append([min(len(a),len(b)), a.mean(), b.mean()])
            support[0] += len(a)
            support[1] += len(b)
    wt, oriented, other = np.transpose(weighted)
    a, b = [float(np.average(x, weights=wt)) for x in (oriented, other)]
    den = 1+a*a+b*b
    sphere = np.array([2*a/den,2*b/den,(den-2)/den])
    np.testing.assert_allclose(sphere[:2]/(1-sphere[2]),[a,b],rtol=1e-12)
    return {"entries": len(df), "strict": survival(df,"strict"), "tolerant": survival(df,"tolerant"),
            "routes": {k:int((df.first_loss == k).sum()) for k in ("Cl","Na","both","censored")},
            "angle_groups": {str(i):{"entries":int(groups.loc[i,"size"]),
                                    "survival":float(groups.loc[i,"mean"])} for i in (1,0)},
            "matched": {"oriented":a,"other":b,"difference":a-b,"group_support":support,
                        "overlap_weight":int(wt.sum()),"bins":len(wt),"DNE":sphere.tolist()}}


def run(out):
    verify_coordinates()
    out.mkdir(parents=True,exist_ok=True)
    frames = pd.concat([follow(seed) for seed in NEW],ignore_index=True)
    assert not frames.duplicated(["seed","Na_atom","Cl_atom","O_atom","start_frame"]).any()
    data = frames.to_csv(index=False,sep="\t",float_format="%.12g").encode()
    (out/"episodes.tsv.gz").write_bytes(gzip.compress(data,mtime=0))
    results = {str(seed):summarize(group) for seed,group in frames.groupby("seed")}
    (out/"molecules.json").write_text(json.dumps(results,indent=2,allow_nan=False)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    run(parser.parse_args().output)

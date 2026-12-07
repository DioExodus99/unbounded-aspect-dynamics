"""Recover the two rate pairs per observer and compare split-half geometry."""

from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd

from models import separation

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "results/after_display"
TASKS = ("word2", "word3", "bar2", "bar3")
FEATURES = {"word2": ("word identity", "word position"), "word3": ("word identity", "letter case"),
            "bar2": ("color target nearest", "tilt target nearest"),
            "bar3": ("color target nearest", "tilt target nearest")}
CONDITIONS = {"word": ("unrelated clue", "related clue"), "bar": ("neutral cue", "switch cue")}


def read_archive(task):
    exp = int(task[-1])
    if task.startswith("word"):
        d = pd.read_csv(ARCHIVE / "word_by_observer.tsv", sep="\t")
        d = d[d.experiment == exp].sort_values("observer")
        def rates(cond):
            return d[["exact_" + cond, "feat_acc_" + cond]].to_numpy()
        return d.observer.to_numpy(), rates("unrelated"), rates("related")

    d = pd.read_csv(ARCHIVE / "bar_cells.tsv", sep="\t")
    d = d[d.experiment == exp]
    pivot = d.pivot(index="subID", columns=["condition", "dimension"], values="target_nearest")
    def rates(cond):
        return pivot[[(cond, "col"), (cond, "ori")]].to_numpy()
    return pivot.index.to_numpy(), rates("neutral"), rates("double")


def cells(task, folder, observers):
    manifest = pd.read_csv(ROOT / "reproducibility/after_display/sources.tsv", sep="\t").set_index("name")
    name = task + ".csv"
    path = folder / name
    if sha256(path.read_bytes()).hexdigest() != manifest.at[name, "sha256"]:
        raise ValueError(f"Source checksum mismatch for {name}")
    d = pd.read_csv(path)
    ids = {sid: i for i, sid in enumerate(observers)}
    answer = []
    if task.startswith("word"):
        d = d[d.congr.notna()].copy()
        d["exact"] = (d.levD == 0).astype(float)
        for (sid, cond, _), block in d.groupby(["subj", "congr", "tdur"], sort=True):
            answer.append((ids[sid], int(cond), [0, 1], block[["exact", "feat_acc"]].to_numpy()))
    else:
        d = d.rename(columns={"Subject": "id", "subID": "id", "cue type": "cue", "probe type": "probe"})
        d = d[d.cue.isin([1, 4])]
        for (sid, cue, probe), block in d.groupby(["id", "cue", "probe"], sort=True):
            dim, period = ("col", 360) if probe == 1 else ("ori", 180)
            candidates = block[[dim, dim + "2", dim + "3"]].to_numpy()
            err = abs((candidates - block.response.to_numpy()[:, None] + period / 2) % period - period / 2)
            near = err == err.min(axis=1, keepdims=True)
            credit = (near[:, 0] / near.sum(axis=1))[:, None]
            answer.append((ids[sid], int(cue == 4), [probe - 1], credit))
    return answer


def split_audit(task, folder, ids, baseline, outcome, seed, draws=256):
    blocks = cells(task, folder, ids)
    shape = (len(ids), 2, 2)
    n = np.zeros(shape)
    total = np.zeros(shape)
    for i, cond, dims, trials in blocks:
        n[i, cond, dims] += 1
        total[i, cond, dims] += trials.mean(axis=0)
    raw = total / n
    discrepancy = float(np.max(abs(raw - np.stack((baseline, outcome), axis=1))))
    assert discrepancy < 1e-8
    rng = np.random.default_rng(seed)
    samples = []
    for rep in range(draws):
        means = np.zeros((2, *shape))
        for i, cond, dims, trials in blocks:
            count = len(trials) // 2
            choice = rng.permutation(len(trials))[:2 * count].reshape(2, count)
            half_means = trials[choice].mean(axis=1)
            for j, dim in enumerate(dims):
                means[:, i, cond, dim] += half_means[:, j]
        means /= n
        angles = [[separation(means[h, :, cond]) for cond in range(2)] for h in range(2)]
        cross = np.mean([abs(angles[a][0] - angles[b][1]).mean() for a in (0, 1) for b in (0, 1)])
        within = np.mean([abs(angles[0][cond] - angles[1][cond]).mean() for cond in (0, 1)])
        samples.append(dict(target=task, split=rep + 1, cross_deg=cross, within_deg=within,
                            difference_deg=cross - within))
    row = dict(target=task, people=len(ids), pairs=len(ids) * (len(ids) - 1) // 2,
               source_trials=sum(len(t) for _, _, _, t in blocks), max_raw_discrepancy=discrepancy,
               full_angle_change_deg=np.abs(separation(baseline) - separation(outcome)).mean())
    for field in ("cross_deg", "within_deg", "difference_deg"):
        row[field] = np.mean([s[field] for s in samples])
    return row, samples

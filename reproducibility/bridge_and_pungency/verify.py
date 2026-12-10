"""Replay the event ledger by frame and the human contrasts directly from the source workbook."""
import argparse
from collections import defaultdict
from io import BytesIO
import json
from pathlib import Path
import re
import sys

import numpy as np
import openpyxl
import pandas as pd
from scipy.linalg import lstsq
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "bridge_water"))
from analyze import load_frames


def distance_vectors(left, right, length):
    delta = left[:, None] - right[None, :]
    return delta - length * np.round(delta / length)


def verify_seed(seed, data):
    xyz, lengths, ids = load_frames(ROOT / "results/bridge_water/trajectories" / str(seed))
    active, na_shell, cl_shell = [], [], []
    beginnings = {}
    for f, (pose, length) in enumerate(zip(xyz, lengths)):
        def matrix(a, b):
            return np.linalg.norm(distance_vectors(pose[ids[a]], pose[ids[b]], length), axis=2)

        sodium, chloride, separation = matrix("Na", "O"), matrix("Cl", "O"), matrix("Na", "Cl")
        near_na, near_cl = sodium <= .32, chloride <= .36
        na_shell.append(near_na)
        cl_shell.append(near_cl)
        shared = set(map(tuple, np.argwhere(near_na[:, None, :] & near_cl[None, :, :])))
        if f:
            for n, c, w in shared - active[-1]:
                if c != np.argmin(separation[n]) or not .4 <= separation[n,c] <= .6:
                    continue
                key = (f, ids["Na"][n], ids["Cl"][c], ids["O"][w])
                beginnings[key] = (n, c, w, sodium[n,w], chloride[c,w])
        active.append(shared)
    assert len(beginnings) == len(data)
    for event in data.itertuples():
        f, na, cl, oxygen = event.start_frame, event.Na_atom, event.Cl_atom, event.O_atom
        n, c, w, rna, rcl = beginnings.pop((f, na, cl, oxygen))
        np.testing.assert_allclose([rna,rcl], [event.na_o_nm,event.cl_o_nm], atol=1e-11)
        h = xyz[f, [oxygen+1, oxygen+2]]
        rays = distance_vectors(xyz[f,[oxygen,cl]], h, lengths[f])
        rays /= np.linalg.norm(rays, axis=2, keepdims=True)
        angle = np.degrees(np.arccos(np.clip((rays[0]*rays[1]).sum(axis=1),-1,1))).max()
        assert abs(angle-event.angle_deg) < 1e-8 and int(angle >= 140) == event.oriented
        missing = {t for t in range(f+1, len(xyz)) if (n,c,w) not in active[t]}
        pairs = {t for t in missing if t+1 in missing}
        end = min(missing, default=len(xyz)-1)
        assert (end-f, bool(missing)) == (event.strict_frames, event.strict_exit)
        assert (max(0,min(pairs, default=len(xyz)-2)-f), bool(pairs)) == (event.tolerant_frames, event.tolerant_exit)
        route = "censored"
        if missing:
            route = { (True,False):"Cl", (False,True):"Na", (False,False):"both" }[
                bool(na_shell[end][n,w]), bool(cl_shell[end][c,w])]
        assert route == event.first_loss
    assert not beginnings


def verify_sensory(workbook, scores):
    book = openpyxl.load_workbook(BytesIO(workbook), data_only=True, read_only=True)

    def participants(sheet):
        return {int(row[0][1:]): row for row in book[sheet].values
                if isinstance(row[0], str) and re.fullmatch(r"A\d+",row[0])}

    ratings = participants("3.4 gLMS")
    thresholds = participants("3.2 Recognition Threshold")
    assert set(ratings) == set(thresholds) == set(range(1,69))
    predictors, targets, owners = [], [], []
    for j, (code, score) in enumerate(scores["carriers"].items()):
        shifts, changes, interactions = [], [], []
        order = defaultdict(lambda: np.zeros(3, dtype=int))
        for person, row in sorted(ratings.items()):
            rt = thresholds[person]
            ratio = rt[13]/rt[28+15*j]
            shifts.append(np.log2(ratio))
            start = 1+20*j

            def values(offset):
                return np.array([v if isinstance(v,(int,float)) else np.nan
                                 for v in row[offset:offset+8]])

            ctl, pungent = values(start), values(start+10)
            lo = np.mean(pungent[:4])-np.mean(ctl[:4])
            hi = np.mean(pungent[4:])-np.mean(ctl[4:])
            changes.append(lo)
            if np.isfinite(lo+hi):
                interactions.append(lo-hi)
            for step in (1,4):
                for a,b in zip(ctl,ctl[step:]):
                    if np.isfinite(a+b):
                        order[step] += [b>a,b==a,b<a]
            if np.isfinite(lo):
                predictors.append([float(h==j) for h in range(4)]+[np.mean(ctl[:4]),np.log2(rt[13]),np.log2(ratio)])
                targets.append(lo)
                owners.append(person)
        assert np.isfinite(changes).all()
        np.testing.assert_allclose(2**np.mean(shifts),score["water_over_carrier_ratio_mean_and_ci"][0])
        assert [sum(np.sign(shifts)==s) for s in (1,0,-1)] == score["lower_tied_higher_thresholds"]
        rho = np.corrcoef(rankdata(np.round(shifts,12)),rankdata(np.round(changes,12)))[0,1]
        np.testing.assert_allclose(rho,score["threshold_vs_low_rating_rho"])
        np.testing.assert_allclose(np.mean(interactions),score["low_minus_high_change_and_ci"][0])
        for gap,label in ((1,"adjacent"),(4,"four_apart")):
            assert list(order[gap]) == [score[label][s] for s in ("correct","ties","reversals")]
    book.close()
    x,y = np.array(predictors),np.array(targets)
    fold = (np.array(owners)-1)%4
    gains = []
    for k in range(4):
        train, test = fold!=k, fold==k
        losses = []
        for design in (x[:,:-1],x):
            beta = lstsq(design[train], y[train], lapack_driver="gelsy")[0]
            losses.append(np.mean((y[test]-design[test]@beta)**2))
        gains.append(losses[0]-losses[1])
    np.testing.assert_allclose(gains,scores["forecast"]["fold_gain"],atol=1e-12)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--workbook",type=Path,required=True)
    args = parser.parse_args()
    data = pd.read_csv(args.directory / "episodes.tsv.gz",sep="\t")
    molecules = json.loads((args.directory / "molecules.json").read_text())
    for seed, group in data.groupby("seed"):
        verify_seed(seed,group)
        assert len(group) == molecules[str(seed)]["entries"]
    verify_sensory(args.workbook.read_bytes(),json.loads((args.directory / "sensory.json").read_text()))
    print(f"Verified all {len(data):,} molecular entries, 4 carrier contrasts, and 4 held-out folds.")

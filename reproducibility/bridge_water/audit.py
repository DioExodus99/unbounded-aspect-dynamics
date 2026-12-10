"""Rebuild the primary result directly and cross-check every chart, forecast and phase."""
from collections import Counter, defaultdict
import csv
import gzip
import json
import math
from pathlib import Path

from mdtraj.formats import XTCTrajectoryFile
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/bridge_water"


def read(path):
    with (gzip.open(path, "rt") if path.suffix == ".gz" else path.open()) as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def primary(directory):
    # Calculate the primary contrast using direct two-frame distance comparisons.
    atoms = json.loads((directory/"setup.json").read_text())["elements"]
    frames = []
    for path in sorted(directory.glob("frame_*.xtc")):
        with XTCTrajectoryFile(str(path)) as source:
            xyz, times, _, boxes = source.read()
        frames.extend(zip(times.tolist(), xyz.astype(float), boxes[:, 0, 0].astype(float)))
    def dist(x, y, length):
        return np.linalg.norm((x-y+length/2) % length-length/2, axis=-1)
    rates = []
    counts = np.zeros(2, dtype=int)
    for f in range(0, 361, 4):
        _, origin, box = frames[f]
        _, later, newbox = frames[f+40]
        for na in atoms["Na"]:
            clans = dist(origin[atoms["Cl"]], origin[na], box)
            if not .40 <= min(clans) <= .60:
                continue
            cl = atoms["Cl"][np.argmin(clans)]
            os = np.array(atoms["O"])
            selected = os[dist(origin[os], origin[na], box) <= .32]
            bridge = dist(origin[selected], origin[cl], box) <= .36
            if not bridge.any() or bridge.all():
                continue
            exit_at_h = dist(later[selected], later[na], newbox) > .32
            rates.append((exit_at_h[bridge].mean(), exit_at_h[~bridge].mean()))
            counts += (sum(bridge), sum(~bridge))
    return len(rates), counts, np.mean(rates, axis=0)


def audit():
    phases, checks, perspectives = [read(OUT/(kind+".tsv.gz"))
                                    for kind in ("phases", "checks", "perspectives")]
    assert len(phases) == len(perspectives) == 3000 and len(checks) == 12000
    assert [int(p["phase"]) for p in phases] == list(range(33173, 36173))
    assert len({p["question"] for p in phases}) == 3000
    assert [p["phase"] for p in phases] == [p["phase"] for p in perspectives]
    assert all(all(record[q] for q in ("Who","What","Where","Why","When","How","If","Can"))
               for record in perspectives)
    grouped = defaultdict(list)
    for row in checks:
        grouped[int(row["phase"])].append(row)
    for p in phases:
        phase = int(p["phase"])
        group = grouped[phase]
        assert [int(r["seed"]) for r in group] == [33173,33923,34673,35423]
        truth = np.array([[float(r["a"]), float(r["b"])] for r in group])
        signs = []
        for index, (r, ab) in enumerate(zip(group, truth)):
            a, b = ab
            x, y, z = (float(r[k]) for k in "XYZ")
            assert abs(x*x+y*y+z*z-1)<4e-12 and z < 1
            assert np.allclose((x/(1-z), y/(1-z)), ab, atol=4e-12, rtol=0)
            if p["node"] in ("forecast", "sphere_forecast"):
                train = np.delete(truth, index, axis=0)
                ordinary = train.mean(axis=0)
                angles = np.arcsin(np.sqrt(train))
                spherical = np.sin(np.arctan2(np.sin(angles).sum(axis=0),
                                              np.cos(angles).sum(axis=0)))**2
                one, two = ((np.full(2, ordinary.mean()), ordinary) if p["node"]=="forecast"
                            else (ordinary, spherical))
                def loss(prob):
                    return (ab - 2*ab*prob + prob**2).mean()
                delta = loss(one) - loss(two)
                assert abs(loss(one)-float(r["baseline_loss"]))<2e-10
                assert abs(loss(two)-float(r["candidate_loss"]))<2e-10
                supported = all(int(rr["ion_origins"])>=8 for rr in group)
            else:
                delta = a-b
                supported = int(r["ion_origins"]) >= 8
            assert abs(delta-float(r["difference"]))<2e-10
            assert supported == (r["verdict"] != "insufficient")
            if supported and abs(delta)>4e-12:
                assert r["verdict"] == ("supports" if delta>0 else "opposes")
            signs.append(r["verdict"])
        aggregate = (signs[0] if len(set(signs))==1 else
                     "insufficient" if "insufficient" in signs else "mixed")
        assert aggregate == p["conclusion"]
    for row in read(OUT/"primary.tsv"):
        series = "bridge_water" if row["series"]=="new" else "matched_water"
        groups, counts, rates = primary(ROOT/"results"/series/"trajectories"/row["seed"])
        assert groups == int(row["ion_origins"])
        assert np.array_equal(counts, [int(row["bridge_obs"]),int(row["control_obs"])])
        assert np.allclose(rates, [float(row["a"]),float(row["b"])], atol=6e-13, rtol=0)
    print("Validated 3000 phases, 12000 checks, 24000 perspectives and eight coordinate-level primary contrasts.")
    return phases, grouped


def browse(phases, grouped):
    pages = OUT/"browse"
    pages.mkdir(exist_ok=True)
    index = ["# Shared water around sodium", "",
             "[Study report](../../notes/BRIDGE_WATER_33173_36172.md) · "
             "[Primary results](primary.tsv) · [Phase table](phases.tsv.gz) · "
             "[All checks](checks.tsv.gz) · [Eight perspectives per phase](perspectives.tsv.gz)", "",
             "Each phase has four checks, in seed order 33173, 33923, 34673 and 35423. "
             "The first three question types report probability differences. The two forecasts report reductions in Brier loss.", ""]
    for first in range(0, len(phases), 100):
        batch = phases[first:first+100]
        start, stop = batch[0]["phase"], batch[-1]["phase"]
        label = f"Phases {start}–{stop}"
        index.append(f"- [{label}](browse/{start}.md)")
        lines = [f"# {label}", "", "[All phases](../README.md)", "",
                 "| Phase | Question | Four seed differences | Conclusion |",
                 "|---:|---|---|---|"]
        for r in batch:
            values = ", ".join(f'{float(v["difference"]):+.5f}'+
                               ('*' if v['verdict']=='insufficient' else '')
                               for v in grouped[int(r["phase"])])
            lines.append(f'| {r["phase"]} | {r["question"]} | {values} | {r["conclusion"]} |')
        lines.extend(["", "An asterisk marks insufficient support. Full precision and denominators appear in the check table."])
        (pages/f"{start}.md").write_text("\n".join(lines)+"\n")
    (OUT/"README.md").write_text("\n".join(index)+"\n")
    summary = Counter((p["node"],p["conclusion"]) for p in phases)
    with (OUT/"summary.tsv").open("w") as stream:
        stream.write("node\tsupports\topposes\tmixed\ttie\tinsufficient\n")
        for k in ("raw","radius_matched","spaced","forecast","sphere_forecast"):
            stream.write(k+"\t"+"\t".join(str(summary[k,s]) for s in
                         ("supports","opposes","mixed","tie","insufficient"))+"\n")


if __name__ == "__main__":
    browse(*audit())

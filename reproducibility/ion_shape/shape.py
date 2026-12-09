"""Compare intrinsic ion geometry, water-shell shape and water exchange on the focal task."""
import argparse
import csv
from collections import Counter
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "focal_view"))
import ions
from common import interval, probability, save, score, select

CUTOFFS = (3.0, 3.2, 3.4)
RADIAL = ions.MODELS["wide_sphere"] + ["water_count", "mean_radius"]
SHAPE = RADIAL + ["spread", "facing", "axial"]
COUNTS = SHAPE + ["present_count", "past_count"]


def normalize(vec):
    return vec / np.linalg.norm(vec, axis=-1, keepdims=True)


def read_templates():
    with (HERE / "ideal_sites.tsv").open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    figures, stats = {}, []
    for name in ("NO3", "NH4"):
        group = [r for r in rows if r["ion"] == name]
        xyz = np.array([[float(r[k + "_A"]) for k in "xyz"] for r in group])
        rays = xyz[1:] - xyz[0]
        figures[name] = rays
        unit = normalize(rays)
        vals = np.linalg.eigvalsh(unit.T @ unit / len(unit))
        angles = np.degrees(np.arccos(np.clip((unit @ unit.T)[np.triu_indices(len(unit), 1)], -1, 1)))
        stats.append(dict(ion=name, charge=group[0]["formal_charge"], sites=len(rays),
                          min_angle=angles.min(), max_angle=angles.max(), mean_angle=angles.mean(),
                          min_eigen=vals[0], middle_eigen=vals[1], max_eigen=vals[2]))
    return figures, stats


def coordinates(source):
    data = []
    for _, bounds, atoms in ions.frames(source):
        box = bounds[:, 1] - bounds[:, 0]
        xyz = np.column_stack([atoms[k] for k in "xyz"]) - bounds[:, 0]
        sets = []
        for kind in (90, 91, 2):
            pos = np.flatnonzero(atoms["type"] == kind)
            pos = pos[np.argsort(atoms["id"][pos])]
            sets.append((atoms["id"][pos].astype(int), xyz[pos]))
        (na, sodium), (cl, chloride), (ox, water) = sets
        water_vec = ions.relative(sodium, water, box)
        pair_vec = ions.relative(sodium, chloride, box)
        data.append(dict(na=na, cl=cl, ox=ox, water=water_vec, lengths=np.linalg.norm(water_vec, axis=2),
                         directions=normalize(water_vec), pair=pair_vec, box=box, sodium=sodium, chloride=chloride))
    assert all(np.array_equal(f["ox"], data[0]["ox"]) for f in data)
    return data


def shell_at(frame, i, j, cutoff):
    valid = frame["lengths"][i] <= cutoff
    unit = frame["directions"][i, valid]
    axis = normalize(frame["pair"][i, j])
    cone = set(np.flatnonzero(valid)[unit @ axis >= 0.5])
    return valid, unit, axis, cone


def features(r, data, cutoff):
    t = r["index"]
    now, past = data[t], data[t-1]
    i = int(np.searchsorted(now["na"], r["who"]))
    j = int(np.searchsorted(now["cl"], r["chloride"]))
    valid, unit, axis, new = shell_at(now, i, j, cutoff)
    _, _, _, old = shell_at(past, i, j, cutoff)
    fake_old = {(k+1) % len(now["ox"]) for k in old}
    entering, leaving = len(new-old), len(old-new)
    assert len(old)+entering-leaving == len(new)
    radii = now["lengths"][i, valid]
    if len(unit):
        moment = unit.T @ unit / len(unit)
        eig = np.linalg.eigvalsh(moment)
        spread = eig[-1]-eig[0]
        facing = np.mean(unit @ axis)
        axial = axis @ moment @ axis - 1/3
        # Isotropic direction fixed by IDs and frame, independent of outcomes and cutoff.
        rng = np.random.default_rng([19168, t, int(r["who"]), int(r["chloride"])])
        other = normalize(rng.normal(size=3))
        fake_facing = np.mean(unit @ other)
        fake_axial = other @ moment @ other - 1/3
        assert abs(axial - (np.mean((unit @ axis)**2)-1/3)) < 1e-12
    else:
        spread = facing = axial = fake_facing = fake_axial = 0.
    norm = 1 + facing**2 + axial**2
    x, y, z = 2*facing/norm, 2*axial/norm, 1-2/norm
    mapped_facing, mapped_axial = x/(1-z), y/(1-z)
    assert np.allclose([facing, axial], [mapped_facing, mapped_axial], atol=1e-14, rtol=0)
    return dict(water_count=len(unit), mean_radius=radii.mean() if len(unit) else 0.,
                spread=spread, facing=facing, axial=axial, fake_facing=fake_facing, fake_axial=fake_axial,
                mapped_facing=mapped_facing, mapped_axial=mapped_axial,
                present_count=len(new), past_count=len(old), stayed=len(new & old), entering=entering,
                leaving=leaving, replacement=min(entering, leaving),
                false_replacement=min(len(new-fake_old), len(fake_old-new)))


def apply_lookup(train, test):
    sizes, hits = Counter(), Counter()
    for r in train:
        key = (r["past_count"], r["present_count"], r["replacement"])
        for state in (key[:2], key):
            sizes[state] += 1
            hits[state] += r["y"]
    frequency = (sum(r["y"] for r in train)+0.5)/(len(train)+1)
    for r in test:
        key = (r["past_count"], r["present_count"], r["replacement"])
        for method, state, parent in (("count_lookup", key[:2], "frequency"), ("exchange_lookup", key, "count_lookup")):
            p = frequency if parent == "frequency" else r[parent]
            r[method] = (hits[state]+20*p)/(sizes[state]+20)


def fit(train, test, method, cols):
    def matrix(rows):
        return [[r[k] for k in cols] for r in rows]
    pred = probability(matrix(train), [r["y"] for r in train], matrix(test))
    for r, p in zip(test, pred, strict=True):
        r[method] = p


def run(source, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out.mkdir(exist_ok=True, parents=True)
    templates, intrinsic = read_templates()
    save(out / "intrinsic.tsv", intrinsic)
    raw, _ = ions.raw(source)
    data = coordinates(source)
    selected = select(raw["test"], "ion")
    keys = [(r["index"], r["who"]) for r in selected]
    phases = {key: i for i, key in enumerate(keys, 18168)}
    first = selected[0]
    published = HERE.parents[1] / "results/focal_view/phases.tsv"
    with published.open() as f:
        previous = [r for r in csv.DictReader(f, delimiter="\t") if r["branch"] == "ion"]
    assert keys == [(int(r["index"]), int(r["who"])) for r in previous]
    assert [r["y"] for r in selected] == [int(r["y"]) for r in previous]
    outputs, scores, intervals, changes = [], [], [], []
    state_tables = []
    for cutoff in CUTOFFS:
        train, test = [[dict(r, **features(r, data, cutoff)) for r in raw[k]] for k in ("train", "test")]
        models = dict(wide_sphere=ions.MODELS["wide_sphere"], radial=RADIAL, shape=SHAPE,
                      wrong_direction=RADIAL+["spread", "fake_facing", "fake_axial"],
                      sphere_decode=RADIAL+["spread", "mapped_facing", "mapped_axial"])
        if cutoff == 3.2:
            models.update(present=SHAPE+["present_count"], counts=COUNTS, exchange=COUNTS+["replacement"],
                          wrong_identity=COUNTS+["false_replacement"])
        for method, cols in models.items():
            fit(train, test, method, cols)
        freq = (sum(r["y"] for r in train)+.5)/(len(train)+1)
        for r in test:
            r["frequency"] = freq
        methods = ["frequency", *models]
        if cutoff == 3.2:
            apply_lookup(train, test)
            methods += ["count_lookup", "exchange_lookup"]
        lookup = {(r["index"], r["who"]): r for r in test}
        primary = [lookup[key] for key in keys]
        assert max(abs(r["wide_sphere"]-float(p["wide_sphere"])) for r,p in zip(primary, previous)) < 1e-10
        assert max(abs(r["shape"]-r["sphere_decode"]) for r in test) < 1e-10
        other = [r for r in test if (r["index"], r["who"]) not in phases]
        for name, group in (("primary", primary), ("other_late", other), ("all_late", test)):
            for m in methods:
                scores.append(dict(cutoff_A=cutoff, sample=name, method=m, n=len(group),
                                   contacts=sum(r["y"] for r in group), brier=score(group, m)))
            if cutoff == 3.2:
                equal = [r for r in group if r["past_count"] == r["present_count"]]
                swap = [r for r in equal if r["replacement"]]
                changes.append(dict(sample=name, n=len(group), equal_counts=len(equal), equal_with_exchange=len(swap),
                                    equal_without_exchange=len(equal)-len(swap), contacts_with=sum(r["y"] for r in swap),
                                    contacts_without=sum(r["y"] for r in equal)-sum(r["y"] for r in swap)))
        if cutoff == 3.2:
            for scope, group in (("early_training", train), ("primary_late", primary), ("other_late", other)):
                n, positive = Counter(), Counter()
                estimates = {}
                for r in group:
                    key = (r["past_count"], r["present_count"], r["replacement"])
                    n[key] += 1
                    positive[key] += r["y"]
                    if scope != "early_training":
                        estimates[key] = r["exchange_lookup"]
                reduced_error = 0.
                for key, size in sorted(n.items()):
                    p = estimates.get(key)
                    h = positive[key]
                    state_tables.append(dict(scope=scope, past_count=key[0], present_count=key[1],
                                             replacement=key[2], cases=size, contacts=h, lookup_probability=p,
                                             misses=size-h))
                    if p is not None:
                        reduced_error += h*(1-p)**2 + (size-h)*p**2
                if estimates:
                    assert abs(reduced_error / len(group) - score(group, "exchange_lookup")) < 1e-14
        if cutoff == 3.2:
            for method, ref in (("shape", "radial"), ("exchange", "counts"), ("exchange_lookup", "count_lookup")):
                intervals.append(interval(primary, method, ref, lambda r: min(7, (r["index"]-124)*8//75)))
        for r in test:
            keep = ["water_count", "mean_radius", "spread", "facing", "axial", "past_count", "present_count",
                    "leaving", "stayed", "entering", "replacement", "false_replacement", *methods]
            outputs.append(dict(cutoff_A=cutoff, frame=r["index"], sodium=r["who"], chloride=r["chloride"],
                                prior_phase=phases.get((r["index"],r["who"]),""), **{k:r[k] for k in keep}, contact=r["y"]))
    save(out/"cases.tsv.gz", outputs)
    save(out/"scores.tsv", scores)
    save(out/"intervals.tsv", intervals)
    save(out/"exchange_counts.tsv", changes)
    save(out/"exchange_states.tsv", state_tables)
    fig = plt.figure(figsize=(10,3.6), layout="constrained")
    frame = data[first["index"]]
    i, j = np.searchsorted(frame["na"], first["who"]), np.searchsorted(frame["cl"], first["chloride"])
    valid, _, axis, _ = shell_at(frame, i, j, 3.2)
    panels = [(templates["NO3"], "Nitrate", "N", "O"), (templates["NH4"], "Ammonium", "N", "H"),
              (frame["water"][i,valid], "Water around sodium", "Na", "O")]
    for col, (rays, title, center, shell) in enumerate(panels, 1):
        ax = fig.add_subplot(1,3,col, projection="3d")
        for ray in rays:
            ax.plot(*np.array([[0.,0.,0.],ray]).T, color="#abb7be", lw=1.6)
        ax.scatter(*rays.T, s=48, color="#bc592d" if shell == "O" else "#748a94", depthshade=False)
        ax.scatter(0,0,0, color="#176e73", s=85, depthshade=False)
        if col == 3:
            ax.quiver(0,0,0,*axis, length=3.4, color="#752989", arrow_length_ratio=.16)
        span = np.max(abs(rays))*1.15
        for setter in (ax.set_xlim, ax.set_ylim, ax.set_zlim): setter(-span,span)
        ax.set_box_aspect((1,1,1))
        ax.set_axis_off()
        ax.set_title(title, fontsize=13, weight="bold")
        ax.text2D(.5,.02, f"Center {center}   ·   {len(rays)} {shell} sites",transform=ax.transAxes,ha="center",fontsize=10)
    fig.savefig(out/"shapes.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trajectory", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    run(args.trajectory, args.out)

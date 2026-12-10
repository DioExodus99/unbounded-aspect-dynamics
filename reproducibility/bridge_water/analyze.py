"""Measure identity-resolved exits, match water groups, and score held-out seeds."""
from itertools import product
import json
from pathlib import Path
import sys

from mdtraj.formats import XTCTrajectoryFile
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results/bridge_water"
sys.path.insert(0, str(HERE.parent/"first_snapshot"))
from plan import write

NEW = (33173, 33923, 34673, 35423)
OLD = (32173, 32373, 32573, 32773)
RADII = (.30, .32, .34)
CHLORIDE = (.34, .36, .38, .40)
RULES = ("overlap", "directional")
HORIZONS = (2, 5, 10, 20, 40)
EVENTS = ("endpoint", "any_exit", "sustained", "replacement", "return")
NODES = ("raw", "radius_matched", "spaced", "forecast", "sphere_forecast")
PRIMARY = (.32, .36, "overlap", 10, "endpoint")
SETTINGS = list(product(RADII, CHLORIDE, RULES, HORIZONS, EVENTS))
DESCRIPTIONS = (
    "Is the event fraction higher for the initially shared water?",
    "Does the shared group have a higher event fraction after matching initial Na–O distance?",
    "Does the shared group have a higher event fraction with nonoverlapping follow-up windows?",
    "Does separate-group arithmetic prediction beat a common probability on a held-out seed?",
    "Does square-root sphere pooling beat separate-group arithmetic prediction on a held-out seed?",
)


def load_frames(directory):
    meta = json.loads((directory/"setup.json").read_text())
    xyz, boxes, times, steps = [], [], [], []
    for path in sorted(directory.glob("*.xtc")):
        with XTCTrajectoryFile(str(path)) as stream:
            coord, time, step, box = stream.read()
        xyz.append(coord)
        boxes.append(box)
        times.extend(time)
        steps.extend(step)
    box = np.concatenate(boxes).astype(float)
    lengths = box[:, 0, 0]
    assert np.allclose(box, lengths[:, None, None]*np.eye(3), atol=1e-6)
    assert np.array_equal(times, np.arange(401)/4) and np.array_equal(steps, np.arange(401)*125)
    pos = np.concatenate(xyz).astype(float)
    assert np.isfinite(pos).all() and np.min(lengths) > 1.7
    return pos, lengths, {key: np.array(value) for key, value in meta["elements"].items()}


def mic(vectors, length):
    return vectors - length * np.rint(vectors/length)


def geometry(pos, length, atoms, radius):
    """Return original waters, fixed-origin features and all subsequent labels."""
    centers, water, chlorides = atoms["Na"], atoms["O"], atoms["Cl"]
    output = {h: [] for h in HORIZONS}
    for i, sodium in enumerate(centers):
        d = np.linalg.norm(mic(pos[:, water]-pos[:, sodium, None], length[:, None, None]), axis=2)
        shell = d <= radius
        for start in range(0, 99):
            f = start*4
            box = length[f]
            offset = mic(pos[f, chlorides]-pos[f, sodium], box)
            sep = np.linalg.norm(offset, axis=1)
            j = sep.argmin()
            if not .40 <= sep[j] <= .60:
                continue
            ids = np.flatnonzero(shell[f])
            if not ids.size:
                continue
            oxy = water[ids]
            cl = pos[f, chlorides[j]]
            cldist = np.linalg.norm(mic(cl-pos[f, oxy], box), axis=1)
            angles = []
            for shift in (1, 2):
                hpos = pos[f, oxy+shift]
                ho, hc = mic(pos[f, oxy]-hpos, box), mic(cl-hpos, box)
                angles.append(np.sum(ho*hc, axis=1) /
                              (np.linalg.norm(ho, axis=1)*np.linalg.norm(hc, axis=1)))
            oriented = np.min(angles, axis=0) <= np.cos(np.deg2rad(140))
            group = np.full(len(ids), start*len(centers)+i)
            base = [group, np.full(len(ids), start), d[f, ids], cldist, oriented]
            for h in HORIZONS:
                if start+h > 100:
                    continue
                last = f+4*h
                past = ~shell[f+1:last+1, ids]
                far = d[f+1:last+1, ids] > radius+.02
                windows = np.lib.stride_tricks.sliding_window_view(far, 5, axis=0)
                sustained = windows.all(axis=-1).any(axis=0)
                absent = past[-1]
                any_exit = past.any(axis=0)
                newcomer = np.any(shell[last] & ~shell[f])
                flags = [absent, any_exit, sustained, absent & newcomer, ~absent & any_exit]
                output[h].append(np.column_stack(base+flags))
    return {h: (np.concatenate(rows) if rows else np.empty((0, 10))) for h, rows in output.items()}


def means_for_groups(keys, selected, events, levels):
    counts = np.bincount(keys[selected], minlength=levels)
    sums = np.column_stack([np.bincount(keys[selected], weights=col[selected], minlength=levels)
                            for col in events.T])
    return counts, sums/np.maximum(counts[:, None], 1)


def reduce_rows(cases, nions, chloride, rule, horizon):
    n = 101*nions
    group, start, r, dcl, orient = cases[:, :5].T
    group = group.astype(int)
    events = cases[:, 5:]
    bridge = (dcl <= chloride) & ((rule == "overlap") | (orient > 0))
    other = dcl > chloride
    result = {}
    for node in NODES[:3]:
        use = (start % horizon == 0) if node == "spaced" else np.ones(len(start), dtype=bool)
        binned = node == "radius_matched"
        keys = group*40 + np.floor(r/.01).astype(int) if binned else group
        levels = n*40 if binned else n
        nb, pb = means_for_groups(keys, bridge & use, events, levels)
        nc, pc = means_for_groups(keys, other & use, events, levels)
        paired = (nb > 0) & (nc > 0)
        counts = [int(nb[paired].sum()), int(nc[paired].sum())]
        if binned:
            ok = paired.reshape(n, 40)
            weight = ok.sum(axis=1)
            pb, pc = [(p.reshape(n, 40, -1)*ok[:, :, None]).sum(axis=1) /
                      np.maximum(1, weight[:, None]) for p in (pb, pc)]
            paired = weight > 0
        support = int(paired.sum())
        a, b = (p[paired].mean(axis=0) if support else np.full(len(EVENTS), np.nan)
                for p in (pb, pc))
        result[node] = (support, *counts, a, b)
    return result


def statistics(directory, historical=False):
    pos, lengths, atoms = load_frames(directory)
    out = {}
    for radius in ([PRIMARY[0]] if historical else RADII):
        geometry_rows = geometry(pos, lengths, atoms, radius)
        for cl, rule, h in product(CHLORIDE, RULES, HORIZONS):
            if historical and (cl, rule, h) != PRIMARY[1:4]:
                continue
            summary = reduce_rows(geometry_rows[h], len(atoms["Na"]), cl, rule, h)
            for ei, event in enumerate(EVENTS):
                for node, (groups, nb, nc, a, b) in summary.items():
                    out[(radius, cl, rule, h, event, node)] = (groups, nb, nc, a[ei], b[ei])
    return out


def chart(a, b):
    d = 1 + a*a + b*b
    return (2*a/d, 2*b/d, (a*a+b*b-1)/d)


def score(rows, seed, node):
    test = rows[seed]
    support = test[0] >= 8
    delta = test[3] - test[4]
    base = candidate = np.nan
    if node in NODES[3:]:
        train = [row for k, row in rows.items() if k != seed]
        support &= all(row[0] >= 8 for row in train)
        p = np.array([row[3:] for row in train])
        true = np.array(test[3:])
        arith = p.mean(axis=0)
        u = np.sqrt(p).mean(axis=0)
        v = np.sqrt(1-p).mean(axis=0)
        sphere = u*u/(u*u+v*v)
        def loss(x):
            return np.mean(true*(1-x)**2+(1-true)*x**2)
        base, candidate = ((loss(arith.mean()), loss(arith)) if node == "forecast"
                           else (loss(arith), loss(sphere)))
        delta = base - candidate
    sign = ("insufficient" if not support else "supports" if delta > 1e-12 else
            "opposes" if delta < -1e-12 else "tie")
    return delta, sign, base, candidate


def rounded(x):
    return round(float(x), 12) if np.isfinite(x) else ""


def run():
    data = {s: statistics(OUT/"trajectories"/str(s)) for s in NEW}
    checks, phases, perspectives = [], [], []
    for j, setting in enumerate(SETTINGS):
        radius, cl, rule, h, event = setting
        label = f"Na–O ≤{radius:.2f} nm, Cl–O ≤{cl:.2f} nm, {rule}, {h} ps, {event}"
        root = 33173+5*j
        for k, node in enumerate(NODES):
            phase = root+k
            method = node if k < 3 else "raw"
            rows = {s: data[s][(*setting, method)] for s in NEW}
            current = []
            for seed in NEW:
                n, nb, nc, a, b = rows[seed]
                delta, sign, base, candidate = score(rows, seed, node)
                x, y, z = chart(a, b)
                rec = dict(phase=phase, seed=seed, ion_origins=n, bridge_obs=nb, control_obs=nc,
                           a=rounded(a), b=rounded(b), X=rounded(x), Y=rounded(y), Z=rounded(z),
                           difference=rounded(delta), baseline_loss=rounded(base),
                           candidate_loss=rounded(candidate), verdict=sign)
                current.append(rec)
            checks.extend(current)
            signs = [r["verdict"] for r in current]
            conclusion = (signs[0] if len(set(signs)) == 1 else
                          "insufficient" if "insufficient" in signs else "mixed")
            q = label + ". " + DESCRIPTIONS[k]
            phases.append(dict(phase=phase, tree=root, parent=root if k else "", NaO_nm=radius,
                               ClO_nm=cl, rule=rule, horizon_ps=h, event=event, node=node,
                               question=q, conclusion=conclusion))
            perspective = dict(Who="Original water IDs around the same sodium, in four seeded boxes.",
                What=q, Where=f"Nearest chloride 0.40–0.60 nm away. {label.split(', '+str(h)+' ps')[0]}.",
                Why="Tests whether initial sharing predicts a different subsequent event probability.",
                When=f"Starting snapshot labels the water. Follow-up is {h} ps on a 0.25 ps grid.",
                How=f"{node}. Four seed differences: "+", ".join(str(r["difference"]) for r in current)+".",
                If="Fewer than eight qualifying ion-origins give insufficient support for the check.",
                Can="Four-seed verdict: "+conclusion+". This endpoint concerns the specified molecular event.")
            perspectives.append(dict(phase=phase, **perspective))
    write(OUT/"checks.tsv.gz", checks)
    write(OUT/"phases.tsv.gz", phases)
    write(OUT/"perspectives.tsv.gz", perspectives)
    j = SETTINGS.index(PRIMARY)
    primary = [dict(series="new", **r) for r in checks if r["phase"] == 33173+5*j]
    for s in OLD:
        d = statistics(ROOT/"results/matched_water/trajectories"/str(s), historical=True)
        n, nb, nc, a, b = d[(*PRIMARY, "raw")]
        x, y, z = chart(a, b)
        primary.append(dict(series="historical", phase="",seed=s, ion_origins=n, bridge_obs=nb,
                       control_obs=nc, a=rounded(a), b=rounded(b), X=rounded(x), Y=rounded(y), Z=rounded(z),
                       difference=rounded(a-b), baseline_loss="", candidate_loss="",
                       verdict="insufficient" if n < 8 else "supports" if a-b > 1e-12 else
                       "opposes" if a-b < -1e-12 else "tie"))
    write(OUT/"primary.tsv", primary)
    return phases, checks


if __name__ == "__main__":
    run()

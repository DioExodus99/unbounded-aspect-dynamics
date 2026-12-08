"""Compare registered positions with independent, ion-centered local signatures."""
import argparse
import csv
from collections import defaultdict
from itertools import permutations
from pathlib import Path

import numpy as np

from extract import ENTRIES, HERE, LANDMARKS

METHODS = ("distance", "weights", "sqrt_sphere", "dne_sphere")
REF = ("3WGV", "A")


def read_atoms(source):
    chains = defaultdict(dict)
    with source.open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            key = (int(row["resid"]), row["atom"])
            chains[row["pdb"], row["chain"]][key] = np.array([float(row[k]) for k in "xyz"])
    return chains


def pocket(atoms):
    candidates = sorted((key[0], coord) for key, coord in atoms.items() if key[1] == "NA")
    selected = [(resid, coord) for resid, coord in candidates if np.linalg.norm(coord-atoms[804, "CA"]) <= 12]
    if len(selected) != 3:
        raise ValueError("The pocket must contain three deposited sodium coordinates")
    ids, coords = zip(*selected)
    return list(ids), np.array(coords)


def register(ref, target):
    """Use remote backbone atoms to assign site labels, independent of local oxygen distances."""
    _, r = pocket(ref)
    _, t = pocket(target)
    common = sorted(key for key in ref.keys() & target.keys() if key[1] == "CA")
    keep = [k for k in common if np.min(np.linalg.norm(r-ref[k], axis=1)) > 8
            and np.min(np.linalg.norm(t-target[k], axis=1)) > 8]
    a, b = (np.array([atoms[k] for k in keep]) for atoms in (target, ref))
    u, _, vt = np.linalg.svd((a-a.mean(0)).T @ (b-b.mean(0)))
    correction = np.diag([1., 1., np.sign(np.linalg.det(u @ vt))])
    rotation = u @ correction @ vt
    fitted = (t-a.mean(0)) @ rotation + b.mean(0)
    costs = np.linalg.norm(fitted[:, None]-r[None, :], axis=2)
    choices = sorted((sum(costs[i,j] for i,j in enumerate(order)), order)
                     for order in permutations(range(3)))
    best, order = choices[0]
    residuals = [costs[i,j] for i,j in enumerate(order)]
    rmsd = np.sqrt(np.mean(np.sum(((a-a.mean(0)) @ rotation-(b-b.mean(0)))**2, axis=1)))
    return order, residuals, (len(keep), rmsd, best, choices[1][0]-best, max(residuals))


def distances(atoms, ion):
    return np.array([min(np.linalg.norm(atoms[resid, name]-ion) for name in names)
                     for resid, (_, names) in LANDMARKS.items()])


def profiles(d):
    inverse_sq = 1/d**2
    p = inverse_sq/inverse_sq.sum()
    a, b = d[:2]/d[2]
    size = a*a+b*b
    return dict(zip(METHODS, (d, p, np.sqrt(p), np.array([2*a, 2*b, size-1])/(1+size))))


def compare(method, x, y):
    chord = np.linalg.norm(x-y)
    if method.endswith("sphere"):
        return float(2*np.arcsin(np.clip(chord/2, 0, 1)))
    return float(chord)


def classify(profile, templates, method):
    scores = sorted((compare(method, profile[method], t[method]), j) for j, t in enumerate(templates))
    return scores[0][1], scores[1][0]-scores[0][0]


def tsv(path, fields, rows):
    def fmt(v):
        return f"{v:.6f}" if isinstance(v, (float, np.floating)) else v
    with path.open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(fields.split())
        writer.writerows([fmt(v) for v in row] for row in rows)


def analyze(source, out):
    chains = read_atoms(source)
    out.mkdir(parents=True, exist_ok=True)
    ref = chains[REF]
    templates = [profiles(distances(ref, ion)) for ion in pocket(ref)[1]]
    sites, matches, alignments, checks, inventory = [], [], [], [], []
    rotation = np.array([[0., -1., 0.], [0., 0., 1.], [-1., 0., 0.]])
    assert np.isclose(np.linalg.det(rotation), 1)
    translation = np.array([13., -7., 29.])
    for entry in ENTRIES:
        for chain in ("A", "C"):
            atoms = chains[entry, chain]
            ids, ions = pocket(atoms)
            labels, residuals, alignment = register(ref, atoms)
            alignments.append((entry, chain, *alignment))
            for (resid, name), point in atoms.items():
                if name == "NA":
                    inventory.append((entry, chain, resid, np.linalg.norm(point-atoms[804,"CA"]), int(resid in ids)))
            moved = {key: point @ rotation + translation for key, point in atoms.items()}
            renamed = atoms.copy()
            renamed[ids[0], "NA"], renamed[ids[1], "NA"] = atoms[ids[1], "NA"], atoms[ids[0], "NA"]
            new_labels, _, _ = register(ref, renamed)
            new_ids, _ = pocket(renamed)
            for i, (resid, ion) in enumerate(zip(ids, ions)):
                label = labels[i]
                profile = profiles(distances(atoms, ion))
                sites.append((entry, chain, resid, f"P{label+1}", residuals[i], *profile["distance"],
                              *profile["weights"], *profile["sqrt_sphere"], *profile["dne_sphere"]))
                rigid = profiles(distances(moved, moved[resid, "NA"]))
                scale = profiles(2*profile["distance"])
                swapped_id = (ids[1], ids[0], ids[2])[i]
                swapped = profiles(distances(renamed, renamed[swapped_id, "NA"]))
                for method in METHODS:
                    pred, margin = classify(profile, templates, method)
                    matches.append((entry, chain, resid, method, f"P{label+1}", f"P{pred+1}",
                                    int(pred == label), margin, int(margin == 0), int((entry, chain)==REF)))
                    pred_swapped, _ = classify(swapped, templates, method)
                    checks.append((entry, chain, resid, method, compare(method, profile[method], rigid[method]),
                                   int(pred_swapped==pred and new_labels[new_ids.index(swapped_id)]==label),
                                   compare(method, profile[method], scale[method])))
    tsv(out/"sites.tsv", "pdb chain na_id position aligned_error_A d_Glu327_A d_Asn776_A d_Asp926_A p_Glu327 p_Asn776 p_Asp926 H_x H_y H_z D_x D_y D_z", sites)
    tsv(out/"predictions.tsv", "pdb chain na_id method registered predicted correct margin exact_tie template", matches)
    tsv(out/"alignment.tsv", "pdb chain backbone_atoms backbone_rmsd_A best_sum_A runner_up_gap_A max_site_error_A", alignments)
    tsv(out/"controls.tsv", "pdb chain na_id method rigid_change relabel_preserves_position_and_prediction doubled_scale_change", checks)
    tsv(out/"pocket_selection.tsv", "pdb chain na_id distance_to_Asp804_CA_A included", inventory)
    for method in METHODS:
        totals = []
        for entry in ENTRIES:
            rows = [r for r in matches if r[0] == entry and r[3] == method and not r[-1]]
            totals.append(f"{entry} {sum(r[6] for r in rows)}/{len(rows)}")
        print(method, ", ".join(totals))
    assert max(r[4] for r in checks) < 1.e-10 and all(r[5] for r in checks)
    assert all(r[6] > 0 if r[3] == "distance" else r[6] < 1.e-10 for r in checks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=HERE/"inputs"/"atoms.tsv")
    parser.add_argument("--out", type=Path, default=HERE.parents[1]/"results"/"ion_view")
    args = parser.parse_args()
    analyze(args.source, args.out)

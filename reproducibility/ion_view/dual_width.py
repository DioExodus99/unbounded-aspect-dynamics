"""Compare UAD dual readings with tensor-inspired three-site widths on deposited structures."""
import argparse
import csv
from itertools import combinations
from math import atan, hypot, log2
from pathlib import Path
from statistics import median

import numpy as np

from analyze import REF, compare, profiles, read_atoms, tsv
from extract import ENTRIES, HERE, LANDMARKS


ROOT = HERE.parents[1]
PAIRS = tuple(combinations(range(3), 2))
METHODS = ("raw_distances", "sqrt_sphere", "widths", "euclidean_pair", "dual_sphere")
SOUTH = np.array([0., 0., -1.])


def geometry(ion, landmarks):
    d = np.linalg.norm(landmarks - ion, axis=1)
    gaps = np.array([np.linalg.norm(landmarks[i] - landmarks[j]) for i, j in PAIRS])
    widths = np.array([(d[i] + d[j] + gap)/2 for (i, j), gap in zip(PAIRS, gaps)])
    return d, profiles(d)["sqrt_sphere"], widths, gaps


def site_features(atoms, sodium_id):
    ion = atoms[sodium_id, "NA"]
    chosen = []
    for residue, (_, names) in LANDMARKS.items():
        name = min(names, key=lambda n: (np.linalg.norm(atoms[residue, n] - ion), n))
        chosen.append((residue, name))
    return geometry(ion, np.array([atoms[k] for k in chosen])), [k[1] for k in chosen]


def mismatches(x, y):
    return compare("sqrt_sphere", x[1], y[1]), np.linalg.norm(x[2]-y[2])


def readings(x, y, scales):
    angle, width_delta = mismatches(x, y)
    a, b = angle/scales[0], width_delta/scales[1]
    r2 = a*a + b*b
    sphere = np.array([2*a, 2*b, r2-1]) / (1+r2)
    encoded = 2**b
    central_angle = compare("dual_sphere", sphere, SOUTH)
    magnitude = hypot(a, b)
    if not (np.allclose(sphere[:2]/(1-sphere[2]), [a, b], atol=1.e-12, rtol=0)
            and abs(log2(encoded)-b) < 1.e-12
            and abs(central_angle - 2*atan(magnitude)) < 1.e-12):
        raise ArithmeticError("DNE round-trip or ranking identity failed")
    return (angle, width_delta, a, b, encoded, *sphere, magnitude, central_angle)


def controls(scales):
    ion = np.zeros(3)
    oxygens = np.array([[1., 0., 0.], [0.5, np.sqrt(3)/2, 0.], [0., 0., 1.]])
    spread = oxygens.copy()
    spread[1, 0] = -0.5
    rotation = np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 1.]])
    shift = np.array([4., -5., 3.])
    original = geometry(ion, oxygens)
    layouts = {"unchanged": original, "angle_60_to_120": geometry(ion, spread),
               "double_all_lengths": geometry(2*ion, 2*oxygens),
               "rotate_translate": geometry(ion @ rotation + shift, oxygens @ rotation + shift)}
    if not (np.allclose(layouts["angle_60_to_120"][2]-original[2], [(np.sqrt(3)-1)/2, 0, 0])
            and np.allclose(layouts["double_all_lengths"][2], 2*original[2])
            and np.allclose(layouts["rotate_translate"][2], original[2])):
        raise ArithmeticError("Unexpected control width")
    for name, outcome in layouts.items():
        row = readings(outcome, original, scales)
        if abs(row[0]) > 1.e-12:
            raise ArithmeticError("The control changed relative radial weights")
        yield (name, *outcome[0], *outcome[2], *row)


def analyze(out):
    atoms = read_atoms(HERE/"inputs"/"atoms.tsv")
    with (ROOT/"results"/"ion_view"/"sites.tsv").open() as source:
        records = list(csv.DictReader(source, delimiter="\t"))
    sites, templates = [], {}
    for row in records:
        key = row["pdb"], row["chain"]
        feature, names = site_features(atoms[key], int(row["na_id"]))
        if key == REF:
            templates[row["position"]] = feature
        sites.append((row, feature, names))
    pair_distances = [mismatches(left, right) for left, right in combinations(templates.values(), 2)]
    scales = tuple(median(values) for values in zip(*pair_distances))
    comparisons, predictions, features = [], [], []
    for row, obs, names in sites:
        key = (row["pdb"], row["chain"], row["na_id"], row["position"])
        is_template = (row["pdb"], row["chain"]) == REF
        features.append((*key, *names, *obs[0], *obs[1], *obs[3], *obs[2]))
        by_method = {m: [] for m in METHODS}
        for label, ref in templates.items():
            dual = readings(obs, ref, scales)
            raw = np.linalg.norm(obs[0]-ref[0])
            comparisons.append((*key, label, int(is_template), raw, *dual))
            for method, score in zip(METHODS, (raw, dual[0], dual[1], dual[-2], dual[-1])):
                by_method[method].append((score, label))
        if ([x[1] for x in sorted(by_method["euclidean_pair"])] !=
            [x[1] for x in sorted(by_method["dual_sphere"])]):
            raise ArithmeticError("Paired score and spherical DNE ranks differ")
        for method, scores in by_method.items():
            (best, label), (second, _), _ = sorted(scores)
            predictions.append((*key, method, label, int(label == row["position"]),
                                int(is_template), second - best, int(second == best)))
    summary = []
    for method in METHODS:
        for entry in (*ENTRIES, "all"):
            selected = [r for r in predictions if not r[7] and r[4] == method and entry in (r[0], "all")]
            summary.append((method, entry, sum(r[6] for r in selected), len(selected)))
    out.mkdir(parents=True, exist_ok=True)
    key_cols = "pdb chain na_id registered"
    dual_cols = "H_angle_rad W_delta_A a b two_to_b S_x S_y S_z pair_norm S_angle_rad"
    tsv(out/"features.tsv", key_cols+" Glu327_O Asn776_O Asp926_O d1_A d2_A d3_A H1 H2 H3 gap12_A gap13_A gap23_A W12_A W13_A W23_A", features)
    tsv(out/"candidates.tsv", key_cols+" candidate template raw_delta_A "+dual_cols, comparisons)
    tsv(out/"predictions.tsv", key_cols+" method predicted correct template margin exact_tie", predictions)
    tsv(out/"summary.tsv", "method pdb correct total", summary)
    tsv(out/"controls.tsv", "layout d1_A d2_A d3_A W12_A W13_A W23_A "+dual_cols, controls(scales))
    tsv(out/"scales.tsv", "median_template_H_angle_rad median_template_W_delta_A", [scales])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT/"results"/"ion_dual_width")
    analyze(parser.parse_args().out)

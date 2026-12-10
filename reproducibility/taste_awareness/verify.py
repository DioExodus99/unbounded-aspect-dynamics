"""Independently check the frozen reference and bilateral forecasts and the phase ledger."""
import argparse
import itertools
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

from score import ROOT, regional_profiles


def reference_check():
    records = pd.read_csv(ROOT/"results/experience_bridge/taste.tsv.gz", sep="\t")
    records = records[records.block.isin([0, 2, 4, 6])]
    by_person = records.pivot(index=["block", "level"], columns="person", values="log_rating")
    by_person = by_person.sort_index()
    totals = {i: [] for i in by_person.columns}
    for i, j in itertools.combinations((0, 2, 4, 6), 2):
        changes = (by_person.loc[j] - by_person.loc[i]).T
        for fold in range(4):
            train = (changes.index-1) % 4 != fold
            residual = changes.loc[~train] - changes.loc[train].mean()
            for person, row in residual.iterrows():
                for dose in row.index:
                    other = row.drop(dose).dropna()
                    if pd.notna(row[dose]) and len(other) >= 6:
                        totals[person].append((row[dose]**2, (row[dose]-other.median())**2))
    return np.sqrt(np.mean([np.mean(v, axis=0) for v in totals.values()], axis=0))


def bilateral_check(folder):
    recipes, regions = regional_profiles(folder/"packaging", folder/"localization.xlsx")
    errors = []
    for recipe, region in zip(recipes, regions):
        for fold in range(4):
            train = np.arange(30) % 4 != fold
            z = (region-region[train].mean(axis=(0, 1)))/region[train].std(axis=(0, 1))
            raw = np.concatenate([recipe.context, z, z**2, z.prod(axis=-1, keepdims=True)], axis=-1)
            design, target, train_rows = [], [], []
            for person in range(30):
                for a, b in ((1, 0), (2, 0), (1, 2)):
                    design.append(raw[person, a]-raw[person, b])
                    target.append(recipe.reports[person, a, 0]-recipe.reports[person, b, 0])
                    train_rows.append(train[person])
            design, y, keep = np.array(design), np.array(target), np.array(train_rows)
            pair = []
            for matrix in (design[:, :-1], design):
                rms = np.sqrt(np.mean(matrix[keep]**2, axis=0))
                x = matrix/np.where(rms > 0, rms, 1)
                width = x.shape[1]
                aug = np.vstack([x[keep], np.eye(width)*np.sqrt(.1*keep.sum())])
                coef = np.linalg.lstsq(aug, np.r_[y[keep], np.zeros(width)], rcond=None)[0]
                pair.append((y[~keep]-x[~keep]@coef)**2)
            errors.extend(np.stack(pair, axis=1))
    return np.sqrt(np.mean(errors, axis=0))


def run(folder, results):
    scores = json.loads(results.read_text())
    for key, estimate in (("water", reference_check()), ("bilateral", bilateral_check(folder))):
        row = scores[key]
        np.testing.assert_allclose(estimate, [row["reference_rmse"], row["augmented_rmse"]], atol=1e-12, rtol=0)
    cards = (ROOT/"results/taste_awareness/README.md").read_text()
    blocks = re.split(r"(?m)^## (\d+) · ", cards)[1:]
    assert [int(n) for n in blocks[::2]] == list(range(46173, 46183))
    for block in blocks[1::2]:
        for word in ("Who", "What", "Where", "Why", "When", "How", "If", "Can"):
            assert block.count("**"+word+"**") == 1
        assert "\n\nFour " in block
    print("Both independent scores agree. Ten consecutive phases have eight perspectives and a four-check record.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("scores", type=Path)
    a = p.parse_args()
    run(a.folder, a.scores)

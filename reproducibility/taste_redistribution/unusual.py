"""Count three prospectively specified combinations of archived taste reports."""

import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "taste_repeats"))
from data import ATTR, PROGRAMS, RULES, profiles, programs, workbook


def paired(m, recipes):
    data = m[:, [PROGRAMS.index(r) for r in recipes]]
    valid = np.isfinite(data).all(axis=(1, 2, 3))
    return data[valid].astype(bool)


def cross(left, right):
    return {
        "neither": int((~left & ~right).sum()),
        "only_left": int((left & ~right).sum()),
        "only_right": int((~left & right).sum()),
        "both": int((left & right).sum()),
    }


def probe(file):
    sheets = workbook(file)
    traces = programs(sheets["Stimuli"])
    assert all(traces[s][:, 0].sum() == 0 for s in ("S04", "S05"))
    for recipe, present, absent in (("S12", "Acid", "Lemon"), ("S13", "Lemon", "Acid")):
        assert traces[recipe][:, ATTR.index(present)].sum() > 0
        assert traces[recipe][:, ATTR.index(absent)].sum() == 0
    assert "Mint" not in ATTR[:5]
    methods, _ = profiles(sheets)
    out = {}
    for method in (0, 3, 4):
        _, profile = methods[method]
        a, b = paired(profile, ("S12", "S13")).transpose(1, 0, 2, 3)
        salt, acid, lemon, mint = [
            ATTR.index(s) for s in ("Salty", "Acid", "Lemon", "Mint")
        ]
        missing_a, missing_b = a[:, lemon].any(axis=1), b[:, acid].any(axis=1)
        raw = cross(missing_a, missing_b)
        stable = a[:, salt, 0] == b[:, salt, 0]
        forward = a[:, acid, 0] & ~a[:, lemon, 0] & b[:, lemon, 0] & ~b[:, acid, 0]
        inverse = a[:, lemon, 0] & ~a[:, acid, 0] & b[:, acid, 0] & ~b[:, lemon, 0]
        stable_counts = {}
        for value in (False, True):
            group = stable & (a[:, salt, 0] == value)
            stable_counts[str(value).lower()] = dict(
                people=int(group.sum()),
                forward=int((group & forward).sum()),
                reverse=int((group & inverse).sum()),
            )
        c = paired(profile, ("S04", "S05"))
        s, m = c[:, :, salt, :], c[:, :, mint, :]
        same = (s & m).any(axis=2)
        any_taste = s.any(axis=2) & m.any(axis=2)
        disjoint = any_taste & ~same
        out[RULES[method]] = dict(
            swapped=dict(
                n=len(a),
                table=raw,
                random_match_expected_count=float(
                    missing_a.sum() * missing_b.sum() / len(a)
                ),
                programmed_counterparts=int(
                    (a[:, acid].any(axis=1) & b[:, lemon].any(axis=1)).sum()
                ),
            ),
            stable=stable_counts,
            undelivered=dict(
                n=len(c),
                s04=int(same[:, 0].sum()),
                s05=int(same[:, 1].sum()),
                either=int(same.any(axis=1).sum()),
                both=int(same.all(axis=1).sum()),
                salt_any=int(s.any(axis=(1, 2)).sum()),
                mint_any=int(m.any(axis=(1, 2)).sum()),
                same_tasting_either=int(any_taste.any(axis=1).sum()),
                disjoint_tasting_either=int(disjoint.any(axis=1).sum()),
                only_disjoint_people=int(
                    (any_taste.any(axis=1) & ~same.any(axis=1)).sum()
                ),
            ),
        )

        def evidence(tasting):
            return tasting[:, lemon].any(axis=1).astype(int) - tasting[:, acid].any(
                axis=1
            ).astype(int)

        delta = evidence(b) - evidence(a)
        credit = (np.sign(delta) + 1) / 2
        avg = float(credit.mean())
        half = float(
            t.ppf(0.975, len(credit) - 1) * credit.std(ddof=1) / np.sqrt(len(credit))
        )
        out[RULES[method]]["reader"] = dict(
            n=len(credit),
            correct=int((delta > 0).sum()),
            ties=int((delta == 0).sum()),
            reversed=int((delta < 0).sum()),
            score=avg,
            ci95=[avg - half, avg + half],
        )
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workbook", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    (args.output / "unusual.json").write_text(
        json.dumps(probe(args.workbook), indent=2) + "\n"
    )

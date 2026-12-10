"""Replay two exploratory follow-ups using the pinned temporal taste workbook."""
import argparse
import itertools
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "taste_repeats"))
from analyze import sphere
from data import ATTR, PROGRAMS, RECIPES, programs, workbook


def beginning_selections(sheet):
    rows = sheet.loc[sheet.Period.eq("A") & sheet.Attribute.eq("Salty")]
    ratings = rows.pivot(index="Consumer", columns="Stimulus", values="Score")
    assert ratings.shape == (49, 18) and set(ratings.columns) == set(PROGRAMS)
    assert len(rows) == ratings.size
    assert np.isin(ratings.fillna(0), [0, 1, 2, 3]).all()
    return ratings.fillna(0).gt(0)


def matching_pairs(courses, ratings):
    names = list(PROGRAMS[:14])
    pairs = list(itertools.combinations(names, 2))
    stages = [[], [], [], []]
    prefix_lengths = {}
    descriptive = []
    for u, v in pairs:
        a, b = courses[u], courses[v]
        if np.array_equal(a[6:, 0], b[6:, 0]):
            continue
        first_differences = np.flatnonzero(np.any(a != b, axis=1))
        prefix = int(first_differences[0])
        prefix_lengths[(u, v)] = prefix
        if prefix < 4:
            continue
        stages[0].append([u, v])
        if prefix < 6:
            continue
        stages[1].append([u, v])
        if not np.array_equal(a[:, 1:], b[:, 1:]):
            continue
        stages[2].append([u, v])
        if a[:, 0].sum() != b[:, 0].sum() or a[:, 0].max() != b[:, 0].max():
            continue
        stages[3].append([u, v])
        descriptive.append(dict(pair=[u, v], first_presentations_only=True,
                                n=len(ratings), counts=[int(ratings[u].sum()), int(ratings[v].sum())]))
    longest = max(prefix_lengths.values(), default=None)
    longest_matches = []
    for pair, length in prefix_lengths.items():
        if length == longest:
            a, b = (courses[n] for n in pair)
            longest_matches.append(dict(pair=list(pair), first_different_second=length + 1,
                                        different_channels=[ATTR[i] for i in np.flatnonzero(a[length] != b[length])]))
    counts = [len(stage) for stage in stages]
    return dict(total_pairs=len(pairs), different_later_salt=len(prefix_lengths),
                exact_prefix_histogram={str(k):sum(v == k for v in prefix_lengths.values())
                                        for k in sorted(set(prefix_lengths.values()))},
                checks=counts, eligible_pairs=stages, longest_common_prefix_seconds=longest,
                longest_matches=longest_matches, participant_comparisons=descriptive,
                sphere_4s_6s=sphere(counts[0] / len(pairs), counts[1] / len(pairs)))


def histogram(values, maximum):
    return np.bincount(values, minlength=maximum + 1).tolist()


def repeat_reporters(courses, ratings):
    presentations = [s for r in RECIPES for s in (r, r + "_2")]
    trials = ratings[presentations].to_numpy()
    n = len(trials)
    per_recipe = trials.reshape(n, len(RECIPES), 2).any(axis=2)
    num_recipes = per_recipe.sum(axis=1)
    num_trials = trials.sum(axis=1)
    positive = num_recipes > 0
    multiple = int((num_recipes >= 2).sum())

    # A person's two repeat responses always travel together. The statistic only
    # uses their OR, so permuting that binary result is exactly equivalent.
    rng = np.random.default_rng(50199)
    simulations = 20000
    null = np.empty(simulations, dtype=int)
    for i in range(simulations):
        permuted = np.stack([rng.permutation(col) for col in per_recipe.T], axis=1)
        null[i] = (permuted.sum(axis=1) >= 2).sum()
    q = per_recipe.mean(axis=0)
    expected = n * (1 - np.prod(1-q) - sum(q[j] * np.prod(np.delete(1-q, j)) for j in range(len(q))))
    no_salt = [s for s in PROGRAMS[:14] if not courses[s][:, 0].any()]
    assert no_salt == ["S04", "S05"]
    background = ratings[no_salt].any(axis=1).to_numpy()
    cross = [[int(((positive == i) & (background == j)).sum()) for j in [False, True]] for i in [False, True]]
    loo = (num_trials.sum() - num_trials) / ((n - 1) * trials.shape[1])
    upper_hits = int((null >= multiple).sum())
    return dict(people=n, late_salt_selections=int(num_trials.sum()), late_salt_trials=int(trials.size),
                people_any=int(positive.sum()), people_multiple_recipes=multiple,
                people_by_positive_trials=histogram(num_trials, trials.shape[1]),
                people_by_distinct_positive_recipes=histogram(num_recipes, len(RECIPES)),
                positive_people_by_recipe=dict(zip(RECIPES, per_recipe.sum(axis=0).tolist())),
                shuffle=dict(simulations=simulations, seed=50199, expected_people=expected,
                             simulated_mean=float(null.mean()), central_95=np.quantile(null, [.025, .975]).tolist(),
                             upper_hits=upper_hits, plus_one_upper_tail=(1+upper_hits)/(1+simulations)),
                no_added_salt_recipes=no_salt, no_added_salt_selections=int(ratings[no_salt].sum().sum()),
                no_added_salt_trials=int(ratings[no_salt].size),
                cross_rows_late_no_yes_cols_background_no_yes=cross,
                late_salt_selections_from_overlap=int(num_trials[background].sum()),
                leave_one_out_denominator=(n-1)*trials.shape[1],
                leave_one_out_positive_count_range=[int(num_trials.sum()-num_trials.max()), int(num_trials.sum()-num_trials.min())],
                leave_one_out_rate_range=[float(loo.min()), float(loo.max())],
                sphere_any_multiple=sphere(positive.mean().item(), multiple/n))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, help="Original data.xlsx; omit to download and verify")
    args = parser.parse_args()
    data = workbook(args.workbook)
    courses = programs(data["Stimuli"])
    ratings = beginning_selections(data["AEF-RATA"])
    print(json.dumps(dict(matching=matching_pairs(courses, ratings),
                          reporters=repeat_reporters(courses, ratings)), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

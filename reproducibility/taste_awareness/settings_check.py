"""Check the proposed factorial settings and replay the published predecessor examples."""
import argparse
import itertools
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "taste_repeats"))
from data import RECIPES, programs, workbook

# Complex-solution order in Béno et al., description of the complex-solution task.
ORDER = "S01 S07 S11 S04 S12 S14 S10 S02 S13 S03 S08 S09 S06 S05 S11_2 S02_2 S08_2 S14_2".split()


def design():
    # Previous ending, recovery interval, target ending, response time.
    levels = np.array(list(itertools.product((-1, 1), repeat=4)))
    columns = [np.ones(len(levels), dtype=int)]
    for size in range(1, 5):
        for interaction in itertools.combinations(range(4), size):
            columns.append(np.prod(levels[:, interaction], axis=1))
    matrix = np.column_stack(columns)
    assert np.array_equal(matrix.T @ matrix, 16 * np.eye(16))
    # Equal two-second bins and flow. Use integer percent of reference strength.
    high_end = [100, 100, 100, 70, 100, 130]
    mild_end = [100, 100, 100, 130, 100, 70]
    assert sorted(high_end) == sorted(mild_end) and high_end[:3] == mild_end[:3]
    return dict(cells=len(levels), rank=int(np.linalg.matrix_rank(matrix)),
                common_start_seconds=6, sum_of_relative_bin_levels_each=sum(high_end), peak_percent_of_reference=max(high_end))


def history(sheets):
    courses = programs(sheets["Stimuli"])
    selected = sheets["AEF-RATA"].query('Period == "A" and Attribute == "Salty"')
    ratings = selected.pivot(index="Consumer", columns="Stimulus", values="Score")
    assert len(ratings) == 49 and len(selected) == 49 * len(ORDER)
    result = []
    for recipe in RECIPES:
        for label in (recipe, recipe + "_2"):
            previous = ORDER[ORDER.index(label)-1]
            salt = courses[previous][:, 0]
            result.append(dict(current=label, previous=previous,
                               mean_stock_percent=[float(salt[-n:].mean()) for n in (2, 5, 10)],
                               beginning_salty=int(ratings[label].fillna(0).gt(0).sum())))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, help="Original data.xlsx, otherwise downloaded")
    args = parser.parse_args()
    print(json.dumps(dict(design=design(), observed_history=history(workbook(args.workbook))), indent=2))

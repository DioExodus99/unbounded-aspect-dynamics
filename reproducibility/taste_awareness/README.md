# Reproduce the two question trees

From the repository root, use Python 3.12 with NumPy, SciPy, pandas and openpyxl. The first command downloads the publicly deposited source workbooks and packaging tables on first use and verifies file hashes. The water-control table was previously deposited in this repository. A second scorer reconstructs both predictions with a different organization of the rows and a separate least-squares solver for the bilateral model.

```sh
python reproducibility/taste_awareness/score.py /tmp/uad-taste-awareness /tmp/uad-scores.json
python reproducibility/taste_awareness/verify.py /tmp/uad-taste-awareness /tmp/uad-scores.json
```

[Ten phase cards and conclusions](../../results/taste_awareness/README.md) · [Published scores](../../results/taste_awareness/scores.json) · [Study design fixed before computing the forecasts](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/af69dc82efcc66b9be8e3f471608822255ecc43f) · [Prospective experiments](LAB_DESIGNS.md)

The crisp numbers are group summaries transcribed from Rama et al., Tables 1–2. The visual report/no-report and cheese-composition comparisons are evidence reviews. The exact binary counterexample is a mathematical construction. The two human protocols have no outcome data. In the water analysis, each other dose is a real rating from the same person and two blocks, so the model cannot prospectively predict before those ratings are available. The hemispheric analysis measures slow hemodynamic amplitudes with the source study’s systemic and movement limitations. The timing evidence from visual experiments identifies candidates for a new taste experiment.

[Source study for the water blocks](https://doi.org/10.17632/b8w4vwgdnn.1) · [Original fNIRS source data](https://doi.org/10.17605/OSF.IO/USY8X) · [Visual recording source study](https://doi.org/10.1038/s41467-022-35117-4)

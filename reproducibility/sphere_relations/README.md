# Reproduce the spherical DNE transfer series

[Protocol committed before fitting](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/9c19e8944c2065e2d254722c19d08069422ff4e3) · [Full results](../../notes/SPHERICAL_DNE_1354_1453.md) · [Input URLs and SHA-256 digests](../after_display/sources.tsv)

From the repository root, put the four source files named below in a directory of your choice. The two study teams supply them on OSF. These commands use Python 3, NumPy, pandas, SciPy and Matplotlib. The original run used Python 3.12, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and Matplotlib 3.10.8.

```sh
mkdir -p ../sphere-input
curl -fL https://osf.io/download/2sy6k/ -o ../sphere-input/word2.csv
curl -fL https://osf.io/download/49wkj/ -o ../sphere-input/word3.csv
curl -fL https://osf.io/download/n56wu/ -o ../sphere-input/bar2.csv
curl -fL https://osf.io/download/cgakb/ -o ../sphere-input/bar3.csv
python reproducibility/sphere_relations/analyze.py ../sphere-input --output ../sphere-reproduction
python reproducibility/sphere_relations/figure.py ../sphere-reproduction/results/sphere_relations
python reproducibility/sphere_relations/check.py ../sphere-reproduction
diff -r notes/sphere_relations ../sphere-reproduction/notes/sphere_relations
diff -r results/sphere_relations ../sphere-reproduction/results/sphere_relations
```

The independent checker also runs directly on the tracked results with the Python standard library alone. Use `python reproducibility/sphere_relations/check.py` from the repository root. The numerical fitting and plot image can vary slightly between software versions.

## How the estimates were made

The analysis reads the [word observer means](../../results/after_display/word_by_observer.tsv) and [bar condition means](../../results/after_display/bar_cells.tsv) and checks them against all four SHA-256-verified original files. We include target-present word trials and the neutral and switch bar trials. Nearest-bar accuracy gives equal shares to tied nearest items. Participants have equal weight, as do the two response features. Word accuracy receives equal weighting across nominal target durations. The code checks the largest discrepancy against a tolerance of 0.00000001 in probability units.

The free-axis sphere fit has three parameters. At scales 0.5, 1 and 2, direct probabilities are divided by the specified scale before lifting. A proper three-dimensional rotation acts on the sphere. Projecting back and multiplying by the scale recovers rates. The loss is the sum of squared differences in these original rate units. A nonlinear least-squares solver starts from the identity, a spherical chord fit and two fixed seeds. We retain the best converged fit. The planar comparator is an orientation-preserving rotation followed by translation. Centering and an orthogonal matrix fit give its least-squares solution. Fits use unbounded decoded predictions and every model's held-out predictions are clipped to [0, 1]. The scores table counts clipped coordinates. A stronger three-parameter baseline predicts the source outcome mean plus a fitted nonnegative multiple of the test observer's difference from the source baseline mean. A fit's mean is computed only on its source experiment.

The reported 95% intervals use 10,000 resamples of target observer records with both competing errors for each selected record kept together. They condition on the fitted source data. The four transfers reuse two pairs of source experiments and do not form four independent replications.

For the angle diagnostic, 256 separately seeded random splits within each cohort estimate variation from using different subsets of the same trials. Pairwise angles use the dot and cross products of unit vectors in the main analysis. The standard-library checker independently uses the planar chord identity. The comparison of distances to constant direct-b and constant spherical-Y circles was added after the transfer calculation and is explicitly exploratory.

[All fitted transformations](../../results/sphere_relations/parameters.json) · [Observer-level predictions at every scale](../../results/sphere_relations/forecasts.tsv) · [Model scores](../../results/sphere_relations/scores.tsv) · [Conditional intervals](../../results/sphere_relations/paired.tsv)

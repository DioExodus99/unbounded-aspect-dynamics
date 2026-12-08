# Reproduce the 3,000 ion-route phases

From the repository root with Python 3.12, NumPy, SciPy and Matplotlib:

```sh
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python reproducibility/ion_routes/release.py --out /tmp/uad-ion-routes
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python reproducibility/ion_routes/verify.py /tmp/uad-ion-routes
diff -rq results/ion_routes /tmp/uad-ion-routes
```

All modeled probabilities are exact distributions or numerical solutions to the stated equations. The energy calculation uses the ideal dilute concentration form and the conventional complete sodium–potassium pump stoichiometry. Feasibility is a strictly positive energetic margin, not a predicted flux. Checks use independent Radau integration for all human trajectories, two-sided conditional null enumeration at rejection boundaries, direct finite-sample pump-family error sums, trajectory identities, file hashes and all 21,000 question labels. PNG bytes may depend on the installed fonts and plotting version.

**Human source.** Neer, Berman, Fisher and Rosenberg, JCI 1967, Table IV. The 12 source columns were converted to ordinal identifiers in their original order. Rates are per day; steady calcium masses are in grams per day. Neither the published standard errors nor the full covariance matrix entered these point reconstructions. The reported values are rounded in the source. A unit of label is tracked without radioactive decay to describe calcium disposition. This reconstruction does not assign anatomical locations to the four functional pools. Uncertainty on the authors' parameters, cohort generalization and alternative compatible compartment models remain unresolved. Source PDF SHA-256: 88b25aad48c4faf7e91201e3709a42d02b8d7463ad30738a6203f771ae579970. [Source PDF](https://www.jci.org/articles/view/105629/pdf)

**Additional figure check.** The 14 marker centers in figure3c_points.tsv were read manually in a crop of PDF page 5, Figure 3C. The crop used PyMuPDF, clip rectangle (78,500,484,671) in page points, and 2.9× scaling in both dimensions. Calibrate x=78 and 1121 to 0 and 18 days, and y=402 and 118 to fractions .01 and .10 on a logarithmic axis. The ±3 pixel range is a sensitivity calculation, not a statistical interval. This post-hoc check distinguishes plotted measurements from the fitted paths.

**Causal detection.** The intervention compares plus-arm and minus-arm successes with equal sample sizes. At fixed total count, both ordinary absolute proportion difference and the probability-sphere angle increase strictly with distance from the balanced split. Conditional permutation therefore gives the same test for both metrics. We require a positive sign and a two-sided p value at most .05. Reported power integrates over both binomial outcomes. Replication probabilities assume independent sampling across instruments. An independent instrument contaminated by the same interference would not yield the claimed artifact control.

**Families.** Aster and Birch name two simulated source reservoirs. Concentrations, sensor calibration, and the auxiliary marker specify what is learnable about their origin. The pump projection is a hypothetical reporter with matched sample access; its s parameter is not an enzyme binding constant. Paired response and marker counts are conditionally independent. The original DNE inverse stereographic map takes the positive-response and positive-marker fractions as its two readings. A zero second coordinate is used for single-channel DNE. On the square-root probability sphere the joint affinity is the product of the two Bernoulli affinities. The chemical designation registry has its own provenance and rebuild instructions.

[Protocol](PROTOCOL.md) · [Pump comparison](PUMP_DESIGN.md) · [Source-family comparison](ION_FAMILIES.md) · [Full report](../../notes/ION_ROUTES_7056_10055.md)

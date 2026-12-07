# Phase 1377 · Word experiment 3, observer 6

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 26.55% | 71.46% | (+0.3358, +0.9039, -0.2648) |
| Related clue | 50.32% | 71.85% | (+0.5687, +0.8121, -0.1303) |

The readings changed by **+23.77 and +0.39 percentage points**. Their spherical separation was 16.34°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.19° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 0.25° from the starting circle that preserves the second direct reading and 10.37° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 26.55% | 71.46% | 16.81 |
| Source target mean | 35.70% | 71.34% | 10.34 |
| Planar translation | 48.27% | 73.54% | 1.88 |
| Mean plus scaled baseline difference | 45.48% | 73.06% | 3.52 |
| Planar rigid motion | 47.92% | 75.00% | 2.80 |
| Spherical rigid rotation | 49.08% | 74.79% | 2.25 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

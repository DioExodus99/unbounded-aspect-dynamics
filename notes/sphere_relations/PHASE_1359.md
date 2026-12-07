# Phase 1359 · Word experiment 2, observer 6

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 23.54% | 66.57% | (+0.3142, +0.8884, -0.3347) |
| Related clue | 55.55% | 64.00% | (+0.6466, +0.7450, -0.1641) |

The readings changed by **+32.01 and -2.57 percentage points**. Their spherical separation was 23.09°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 7.49° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 1.70° from the starting circle that preserves the second direct reading and 14.52° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 23.54% | 66.57% | 22.71 |
| Source target mean | 45.13% | 67.86% | 7.86 |
| Planar translation | 42.38% | 66.74% | 9.51 |
| Mean plus scaled baseline difference | 43.33% | 67.13% | 8.91 |
| Planar rigid motion | 42.24% | 67.21% | 9.68 |
| Spherical rigid rotation | 41.58% | 66.63% | 10.05 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

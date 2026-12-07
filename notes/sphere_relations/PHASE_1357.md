# Phase 1357 · Word experiment 2, observer 4

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 14.48% | 68.92% | (+0.1935, +0.9214, -0.3369) |
| Related clue | 22.00% | 66.68% | (+0.2947, +0.8932, -0.3396) |

The readings changed by **+7.52 and -2.24 percentage points**. Their spherical separation was 6.02°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 6.40° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 1.71° from the starting circle that preserves the second direct reading and 3.86° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 14.48% | 68.92% | 5.55 |
| Source target mean | 45.13% | 67.86% | 16.38 |
| Planar translation | 33.32% | 69.10% | 8.19 |
| Mean plus scaled baseline difference | 37.41% | 68.67% | 10.99 |
| Planar rigid motion | 33.69% | 71.05% | 8.83 |
| Spherical rigid rotation | 32.37% | 70.72% | 7.87 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

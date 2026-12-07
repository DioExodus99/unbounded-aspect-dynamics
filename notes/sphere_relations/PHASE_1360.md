# Phase 1360 · Word experiment 2, observer 7

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 17.71% | 74.03% | (+0.2242, +0.9374, -0.2663) |
| Related clue | 35.99% | 76.24% | (+0.4208, +0.8913, -0.1691) |

The readings changed by **+18.28 and +2.21 percentage points**. Their spherical separation was 12.87°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 4.69° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 1.49° from the starting circle that preserves the second direct reading and 6.59° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 17.71% | 74.03% | 13.02 |
| Source target mean | 45.13% | 67.86% | 8.77 |
| Planar translation | 36.55% | 74.20% | 1.49 |
| Mean plus scaled baseline difference | 39.52% | 72.01% | 3.90 |
| Planar rigid motion | 37.73% | 75.54% | 1.32 |
| Spherical rigid rotation | 36.67% | 75.60% | 0.66 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

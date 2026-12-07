# Phase 1355 · Word experiment 2, observer 2

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 22.20% | 79.14% | (+0.2649, +0.9446, -0.1936) |
| Related clue | 47.93% | 81.01% | (+0.5083, +0.8591, -0.0605) |

The readings changed by **+25.73 and +1.86 percentage points**. Their spherical separation was 16.69°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 6.17° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 1.14° from the starting circle that preserves the second direct reading and 11.63° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 22.20% | 79.14% | 18.24 |
| Source target mean | 45.13% | 67.86% | 9.51 |
| Planar translation | 41.04% | 79.32% | 5.01 |
| Mean plus scaled baseline difference | 42.46% | 75.35% | 5.56 |
| Planar rigid motion | 43.01% | 79.84% | 3.58 |
| Spherical rigid rotation | 42.35% | 80.32% | 3.98 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

# Phase 1358 · Word experiment 2, observer 5

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 12.61% | 74.30% | (+0.1608, +0.9478, -0.2755) |
| Related clue | 32.85% | 69.94% | (+0.4113, +0.8758, -0.2524) |

The readings changed by **+20.24 and -4.37 percentage points**. Their spherical separation was 15.04°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 4.85° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 3.07° from the starting circle that preserves the second direct reading and 10.25° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 12.61% | 74.30% | 14.64 |
| Source target mean | 45.13% | 67.86% | 8.81 |
| Planar translation | 31.45% | 74.48% | 3.36 |
| Mean plus scaled baseline difference | 36.19% | 72.19% | 2.85 |
| Planar rigid motion | 32.75% | 76.66% | 4.76 |
| Spherical rigid rotation | 31.29% | 76.74% | 4.94 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

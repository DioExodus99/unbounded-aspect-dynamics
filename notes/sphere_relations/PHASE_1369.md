# Phase 1369 · Word experiment 2, observer 16

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 38.54% | 76.56% | (+0.4444, +0.8827, -0.1529) |
| Related clue | 53.58% | 81.73% | (+0.5482, +0.8361, -0.0230) |

The readings changed by **+15.04 and +5.16 percentage points**. Their spherical separation was 9.91°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 6.80° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 3.09° from the starting circle that preserves the second direct reading and 5.24° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 38.54% | 76.56% | 11.25 |
| Source target mean | 45.13% | 67.86% | 11.49 |
| Planar translation | 57.39% | 76.74% | 4.44 |
| Mean plus scaled baseline difference | 53.14% | 73.66% | 5.71 |
| Planar rigid motion | 58.69% | 74.57% | 6.22 |
| Spherical rigid rotation | 59.54% | 74.60% | 6.57 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

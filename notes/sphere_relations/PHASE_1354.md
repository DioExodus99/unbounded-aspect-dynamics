# Phase 1354 · Word experiment 2, observer 1

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 6.52% | 67.05% | (+0.0897, +0.9224, -0.3757) |
| Related clue | 29.26% | 65.43% | (+0.3866, +0.8645, -0.3213) |

The readings changed by **+22.73 and -1.62 percentage points**. Their spherical separation was 17.68°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 4.12° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 1.22° from the starting circle that preserves the second direct reading and 7.45° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 6.52% | 67.05% | 16.12 |
| Source target mean | 45.13% | 67.86% | 11.36 |
| Planar translation | 25.37% | 67.22% | 3.03 |
| Mean plus scaled baseline difference | 32.21% | 67.44% | 2.53 |
| Planar rigid motion | 25.54% | 70.52% | 4.46 |
| Spherical rigid rotation | 23.66% | 70.06% | 5.14 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

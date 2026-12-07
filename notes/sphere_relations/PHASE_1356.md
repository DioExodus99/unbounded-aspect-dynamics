# Phase 1356 · Word experiment 2, observer 3

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 13.33% | 67.78% | (+0.1804, +0.9177, -0.3539) |
| Related clue | 37.53% | 78.71% | (+0.4264, +0.8942, -0.1361) |

The readings changed by **+24.20 and +10.93 percentage points**. Their spherical separation was 18.96°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 5.54° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 7.46° from the starting circle that preserves the second direct reading and 3.18° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 13.33% | 67.78% | 18.78 |
| Source target mean | 45.13% | 67.86% | 9.37 |
| Planar translation | 32.17% | 67.96% | 8.50 |
| Mean plus scaled baseline difference | 36.66% | 67.92% | 7.65 |
| Planar rigid motion | 32.37% | 70.11% | 7.09 |
| Spherical rigid rotation | 30.96% | 69.71% | 7.88 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

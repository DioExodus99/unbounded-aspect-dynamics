# Phase 1368 · Word experiment 2, observer 15

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 5.22% | 57.42% | (+0.0783, +0.8619, -0.5010) |
| Related clue | 41.82% | 70.95% | (+0.4984, +0.8455, -0.1917) |

The readings changed by **+36.60 and +13.53 percentage points**. Their spherical separation was 30.25°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 7.62° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 9.76° from the starting circle that preserves the second direct reading and 1.80° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 5.22% | 57.42% | 27.59 |
| Source target mean | 45.13% | 67.86% | 3.20 |
| Planar translation | 24.06% | 57.59% | 15.71 |
| Mean plus scaled baseline difference | 31.36% | 61.15% | 10.14 |
| Planar rigid motion | 22.65% | 61.25% | 15.19 |
| Spherical rigid rotation | 20.70% | 60.21% | 16.75 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

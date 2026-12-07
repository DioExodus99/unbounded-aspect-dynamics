# Phase 1384 · Word experiment 3, observer 13

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 20.88% | 56.06% | (+0.3075, +0.8257, -0.4729) |
| Related clue | 29.70% | 64.59% | (+0.3945, +0.8581, -0.3285) |

The readings changed by **+8.82 and +8.53 percentage points**. Their spherical separation was 9.85°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 4.06° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 6.73° from the starting circle that preserves the second direct reading and 3.45° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 20.88% | 56.06% | 8.68 |
| Source target mean | 35.70% | 71.34% | 6.38 |
| Planar translation | 42.60% | 58.14% | 10.20 |
| Mean plus scaled baseline difference | 41.07% | 61.07% | 8.42 |
| Planar rigid motion | 44.09% | 59.04% | 10.91 |
| Spherical rigid rotation | 44.10% | 56.95% | 11.53 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

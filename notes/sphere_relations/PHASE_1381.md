# Phase 1381 · Word experiment 3, observer 10

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 44.27% | 70.53% | (+0.5228, +0.8330, -0.1810) |
| Related clue | 43.26% | 72.14% | (+0.5067, +0.8449, -0.1712) |

The readings changed by **-1.01 and +1.61 percentage points**. Their spherical separation was 1.28°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 9.31° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 1.09° from the starting circle that preserves the second direct reading and 1.26° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 44.27% | 70.53% | 1.34 |
| Source target mean | 35.70% | 71.34% | 5.38 |
| Planar translation | 65.99% | 72.61% | 16.07 |
| Mean plus scaled baseline difference | 59.28% | 72.33% | 11.33 |
| Planar rigid motion | 65.63% | 76.15% | 16.07 |
| Spherical rigid rotation | 69.96% | 76.03% | 19.08 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

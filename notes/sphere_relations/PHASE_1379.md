# Phase 1379 · Word experiment 3, observer 8

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 38.02% | 67.19% | (+0.4765, +0.8420, -0.2532) |
| Related clue | 56.25% | 71.35% | (+0.6163, +0.7817, -0.0956) |

The readings changed by **+18.23 and +4.17 percentage points**. Their spherical separation was 12.58°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 4.39° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 2.66° from the starting circle that preserves the second direct reading and 5.93° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 38.02% | 67.19% | 13.22 |
| Source target mean | 35.70% | 71.34% | 14.53 |
| Planar translation | 59.74% | 69.27% | 2.87 |
| Mean plus scaled baseline difference | 54.41% | 69.73% | 1.74 |
| Planar rigid motion | 59.82% | 72.09% | 2.57 |
| Spherical rigid rotation | 62.89% | 71.22% | 4.70 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

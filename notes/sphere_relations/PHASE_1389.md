# Phase 1389 · Word experiment 3, observer 18

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 42.12% | 78.11% | (+0.4713, +0.8740, -0.1188) |
| Related clue | 64.58% | 72.92% | (+0.6628, +0.7483, -0.0263) |

The readings changed by **+22.46 and -5.20 percentage points**. Their spherical separation was 14.19°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.68° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 3.00° from the starting circle that preserves the second direct reading and 12.48° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 42.12% | 78.11% | 16.30 |
| Source target mean | 35.70% | 71.34% | 20.45 |
| Planar translation | 63.84% | 80.19% | 5.17 |
| Mean plus scaled baseline difference | 57.60% | 78.23% | 6.20 |
| Planar rigid motion | 62.61% | 83.42% | 7.56 |
| Spherical rigid rotation | 66.20% | 84.83% | 8.50 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

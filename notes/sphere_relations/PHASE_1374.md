# Phase 1374 · Word experiment 3, observer 3

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 36.46% | 73.96% | (+0.4341, +0.8805, -0.1905) |
| Related clue | 49.59% | 74.95% | (+0.5487, +0.8293, -0.1063) |

The readings changed by **+13.13 and +1.00 percentage points**. Their spherical separation was 8.67°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 4.47° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 0.63° from the starting circle that preserves the second direct reading and 5.68° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 36.46% | 73.96% | 9.31 |
| Source target mean | 35.70% | 71.34% | 10.15 |
| Planar translation | 58.18% | 76.04% | 6.12 |
| Mean plus scaled baseline difference | 53.20% | 75.00% | 2.55 |
| Planar rigid motion | 57.47% | 78.64% | 6.15 |
| Spherical rigid rotation | 60.16% | 79.01% | 8.00 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

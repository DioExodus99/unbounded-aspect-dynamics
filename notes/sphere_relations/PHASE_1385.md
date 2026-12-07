# Phase 1385 · Word experiment 3, observer 14

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 15.62% | 73.16% | (+0.2004, +0.9382, -0.2823) |
| Related clue | 39.20% | 67.00% | (+0.4892, +0.8362, -0.2480) |

The readings changed by **+23.57 and -6.16 percentage points**. Their spherical separation was 17.73°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 4.02° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 4.29° from the starting circle that preserves the second direct reading and 13.01° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 15.62% | 73.16% | 17.23 |
| Source target mean | 35.70% | 71.34% | 3.94 |
| Planar translation | 37.34% | 75.24% | 5.97 |
| Mean plus scaled baseline difference | 36.98% | 74.38% | 5.45 |
| Planar rigid motion | 36.87% | 75.41% | 6.17 |
| Spherical rigid rotation | 36.77% | 75.30% | 6.12 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

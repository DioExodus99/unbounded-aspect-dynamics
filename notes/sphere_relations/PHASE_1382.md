# Phase 1382 · Word experiment 3, observer 11

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 19.90% | 65.49% | (+0.2711, +0.8919, -0.3619) |
| Related clue | 39.78% | 66.99% | (+0.4951, +0.8337, -0.2445) |

The readings changed by **+19.88 and +1.50 percentage points**. Their spherical separation was 14.91°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.26° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 1.07° from the starting circle that preserves the second direct reading and 6.64° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 19.90% | 65.49% | 14.10 |
| Source target mean | 35.70% | 71.34% | 4.22 |
| Planar translation | 41.62% | 67.57% | 1.36 |
| Mean plus scaled baseline difference | 40.31% | 68.41% | 1.07 |
| Planar rigid motion | 42.02% | 68.29% | 1.83 |
| Spherical rigid rotation | 42.30% | 67.37% | 1.80 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)

# Phase 1376 · Word experiment 3, observer 5

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 20.31% | 68.75% | (+0.2683, +0.9082, -0.3211) |
| Related clue | 40.34% | 68.64% | (+0.4938, +0.8402, -0.2241) |

The readings changed by **+20.02 and -0.11 percentage points**. Their spherical separation was 14.63°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.16° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 0.08° from the starting circle that preserves the second direct reading and 8.10° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 20.31% | 68.75% | 14.16 |
| Source target mean | 35.70% | 71.34% | 3.79 |
| Planar translation | 42.03% | 70.83% | 1.96 |
| Mean plus scaled baseline difference | 40.63% | 70.94% | 1.64 |
| Planar rigid motion | 42.05% | 71.57% | 2.40 |
| Spherical rigid rotation | 42.42% | 71.02% | 2.23 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
